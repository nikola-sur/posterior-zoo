"""Reproduce the DS1 split audit. Requires Python 3.9+ and optionally MrBayes 3.2.7a.
python generator/ds1_reference.py --workdir ./ds1
python generator/ds1_reference.py --workdir ./ds1 --mrbayes /absolute/path/to/mb
Public upstream inputs are cached locally. Output is written to stdout.
"""
import argparse
import ast
import re
import statistics
import subprocess
import urllib.request
from pathlib import Path

BASE = "https://raw.githubusercontent.com/zcrabbit/vbpi-nf/ba68c5d3beba22c94aa79f68ee0631f6d222432b/data/"
SPECIES = {"Eleutherodactylus_cuneatus", "Gastrophryne_carolinensis", "Nesomantis_thomasseti"}
SEEDS = (104729, 130363, 15485863)


def download(relative_path, local_path):
    if not local_path.exists():
        body = urllib.request.urlopen(BASE + relative_path, timeout=90).read()
        local_path.write_bytes(body)
    return local_path.read_text()


def has_split(newick, target, taxa):
    numbers = re.sub(r":[-+.\dEe]+", "", newick[newick.index("("):].strip().rstrip(";"))
    tree = ast.literal_eval(numbers)
    clades = set()

    def visit(node):
        if isinstance(node, int):
            return frozenset((node,))
        members = frozenset.union(*(visit(child) for child in node))
        clades.add(members)
        return members

    if visit(tree) != taxa:
        raise ValueError("Unexpected tip set")
    return target in clades or taxa - target in clades


def translate(text):
    table = re.search(r"\btranslate\s+(.*?);", text, flags=re.I | re.S).group(1)
    names = dict((name, int(number)) for number, name in re.findall(r"(\d+)\s+([^\s,;]+)", table))
    return frozenset(names[s] for s in SPECIES), frozenset(names.values())


def reference(workdir):
    means = []
    credible_means = []
    for rep in range(1, 11):
        raw = download(f"raw_data_DS1-11/DS1/rep_{rep}/DS1.trprobs", workdir / f"rep_{rep}.trprobs")
        target, taxa = translate(raw)
        weights = []
        for line in raw.splitlines():
            if line.lstrip().startswith("tree tree_"):
                p = float(re.search(r"\[&W ([^\]]+)\]", line)[1])
                weights.append((p, has_split(line, target, taxa)))
        full = sum(p for p, _ in weights)
        if not 0.998 < full < 1.002:
            raise ValueError(f"Unexpected total tree weight: {full}")
        cumulative = 0
        marked = 0
        cutoff = None
        for p, present in weights:
            cumulative += p
            marked += p * present
            if cutoff is None and cumulative >= 0.95 * full:
                cutoff = marked / cumulative
        means.append(marked / full)
        credible_means.append(cutoff)
        print(f"reference {rep:2d}: {means[-1]:.6f}")
    print(f"full mean {statistics.mean(means):.5f}, range {min(means):.4f}–{max(means):.4f}")
    print(f"95%-set mean {statistics.mean(credible_means):.5f}")


def run_chains(workdir, mb):
    raw = download("hohna_datasets_fasta/DS1.fasta", workdir / "DS1.fasta")
    matrix = []
    for entry in raw.split(">")[1:]:
        name, *lines = entry.splitlines()
        sequence = "".join(lines).strip()
        if len(sequence) != 1949:
            raise ValueError("Unexpected sequence length")
        matrix.append(f"{name.strip()} {sequence}")
    if len(matrix) != 27:
        raise ValueError("Unexpected number of taxa")
    for idx, seed in enumerate(SEEDS, 1):
        name = f"ds1-{idx}.nex"
        tree_file = workdir / (name + ".t")
        if not tree_file.exists():
            content = f"""#NEXUS
begin data;
dimensions ntax=27 nchar=1949;
format datatype=dna missing=? gap=-;
matrix
{chr(10).join(matrix)}
;
end;
begin mrbayes;
set autoclose=yes nowarn=yes seed={seed} swapseed=63151;
lset nst=1 rates=equal; prset statefreqpr=fixed(equal) brlenspr=unconstrained:exp(10);
mcmcp ngen=1000000 nruns=1 nchains=1 samplefreq=100 printfreq=100000 diagnfreq=1000;
mcmc;
end;
"""
            (workdir / name).write_text(content)
            with (workdir / f"ds1-{idx}.log").open("w") as log:
                subprocess.run([mb, name], cwd=workdir, stdout=log, stderr=subprocess.STDOUT, check=True)
        raw_trees = tree_file.read_text()
        target, taxa = translate(raw_trees)
        retained = []
        for line in raw_trees.splitlines():
            match = re.match(r"\s*tree gen\.(\d+)\s", line)
            if match and int(match[1]) > 250_000:
                retained.append(has_split(line, target, taxa))
        if len(retained) != 7500:
            raise ValueError(f"Incomplete chain in {tree_file}")
        print(f"seed {seed}, retained {len(retained)}, support {statistics.mean(retained):.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workdir", type=Path, required=True)
    parser.add_argument("--mrbayes", help="MrBayes 3.2.7a executable path or command")
    args = parser.parse_args()
    args.workdir.mkdir(parents=True, exist_ok=True)
    reference(args.workdir)
    if args.mrbayes:
        run_chains(args.workdir, args.mrbayes)
