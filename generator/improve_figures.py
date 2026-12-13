"""Deterministic, independently evaluated probability views for the public catalogue.

Run from any directory: python generator/improve_figures.py --output dist
No sampling or network access. All finite targets are reconstructed from their
mathematical definitions. The inpainting input is a small attributed CC0 extract.
"""
import argparse
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import permutations, product
import hashlib
import json
import math
import os
from pathlib import Path
import shutil

os.environ.setdefault('MPLCONFIGDIR', '/tmp/posterior-zoo-matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import numpy as np
from scipy.special import logsumexp, softmax
from scipy.stats import norm, multivariate_normal

ROOT = Path(__file__).resolve().parents[1]
INK, TEAL, ORANGE = '#4945bb', '#007c79', '#c34630'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                    'axes.spines.top': False, 'axes.spines.right': False,
                    'axes.labelcolor': '#364258', 'xtick.color': '#566277',
                    'ytick.color': '#566277', 'axes.edgecolor': '#a0abba'})


def pedigree():
    """Exact rational posterior for Table VII, marginalized over untyped child."""
    founder = [Fraction(1, 16), Fraction(6, 16), Fraction(9, 16)]
    mass = {}
    for m, f in product(range(3), repeat=2):
        a, b = Fraction(m, 2), Fraction(f, 2)
        transmission = [(1-a)*(1-b), a*(1-b)+b*(1-a), a*b]
        for child in range(3):
            mass[m, f, child] = founder[m]*founder[f]*transmission[1]**17*transmission[2]**17*transmission[child]
    total = sum(mass.values())
    mass = {k: v/total for k, v in mass.items()}
    joint = np.array([[float(sum(v for k, v in mass.items() if k[:2] == (m, f))) for f in range(3)] for m in range(3)])
    assert sum(v > 0 for v in mass.values()) == 7
    assert abs(joint[2].sum() - .49999872843747856) < 1e-14
    return joint


def triangulations(n=12):
    """Integer partition weights, lambda=2, by mid-path height and area."""
    layer = {(0, 0, 0, 0): 1}
    for t in range(1, 2*n+1):
        nxt = defaultdict(int)
        for (i, j, area, mid), count in layer.items():
            for u, v in ((i+1, j), (i, j+1)):
                if max(u, v) <= n:
                    nxt[u, v, area+abs(u-v), u-v if t == n else mid] += count
        layer = nxt
    assert sum(layer.values()) == math.comb(2*n, n)
    weights = defaultdict(int)
    for (_, _, area, mid), count in layer.items():
        weights[mid] += count * 2**area
    heights = sorted(weights)
    total = sum(weights.values())
    p = np.array([weights[h]/total for h in heights])
    assert np.allclose(p, p[::-1], atol=1e-15)
    assert abs(sum(p)-1) < 1e-14
    return heights, p


def hexagons(k=5):
    """Enumerate each perfect or near-perfect matching once, by unmatched pair."""
    edges = [(6*i+j, 6*i+(j+1) % 6) for i in range(k) for j in range(6)]
    edges += [(6*i+3, 6*(i+1)) for i in range(k-1)]
    u, v = 6*k, 6*k+1
    edges += [(u, 0), (6*(k-1)+3, v)]
    neighbors = {i: [] for i in range(6*k+2)}
    for a, b in edges:
        neighbors[a].append(b); neighbors[b].append(a)
    counts = Counter()
    def visit(remaining, holes):
        if not remaining:
            counts[holes] += 1
            return
        a = min(remaining)
        rest = remaining - {a}
        if len(holes) < 2:
            visit(rest, holes+(a,))
        for b in neighbors[a]:
            if b in rest:
                visit(rest-{b}, holes)
    visit(frozenset(neighbors), ())
    assert counts[()] == 1 and counts[(u, v)] == 32
    assert sum(counts.values()) == 463
    return np.array([counts[()], counts[(u, v)], sum(counts.values())-counts[()]-counts[(u, v)]])


def orientations(n=6):
    """Enumerate Q_n via all directed four-cycle reversals from central state."""
    arcs = [('x0', 's'), ('x0', 'x1')]
    for i in range(1, n+1):
        for side in ('v', 'w'):
            bar = f'{side}bar{i}'
            arcs.append((f'x{i}', bar))
            if i >= 2:
                arcs.extend([(f'{side}{i}', bar), (f'{side}{i}', 'x0')])
            arcs.extend([(bar, f'{side}{i+1}'), (bar, f'x{i+1}')]
                        if i < n else [(bar, 's'), (bar, 't')])
    adjacent = defaultdict(set)
    lookup = {frozenset(e): i for i, e in enumerate(arcs)}
    for a, b in arcs:
        adjacent[a].add(b); adjacent[b].add(a)
    cycles = set()
    for a in adjacent:
        for b in adjacent[a]:
            for c in adjacent[b]-{a}:
                for d in (adjacent[c] & adjacent[a])-{b}:
                    ring = [(a, b), (b, c), (c, d), (d, a)]
                    mask = sum(1 << lookup[frozenset(e)] for e in ring)
                    direction = sum(1 << lookup[frozenset(e)] for e in ring if arcs[lookup[frozenset(e)]] != e)
                    cycles.add((mask, min(direction, mask ^ direction)))
    seen, queue = {0}, deque([0])
    while queue:
        state = queue.popleft()
        for mask, direction in cycles:
            if state & mask in (direction, direction ^ mask):
                new = state ^ mask
                if new not in seen:
                    seen.add(new); queue.append(new)
    left = sum(1 << i for i, (a, b) in enumerate(arcs) if a.startswith('v') and b == 'x0')
    right = sum(1 << i for i, (a, b) in enumerate(arcs) if a.startswith('w') and b == 'x0')
    counts = [sum(bool(s & left) for s in seen), sum(not(s & (left | right)) for s in seen), sum(bool(s & right) for s in seen)]
    assert counts == [121, 1, 121] and len(seen) == 243
    return np.array(counts)


def associations():
    """Sum gated injective partial assignments from Oh et al., Fig. 5."""
    centers = [(0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)]
    observed = [(0.33,0.07),(-1.50,0.58),(-0.02,-0.77),(-0.01,-0.66),(-0.44,-1.19),(1.45,-1.30),(-0.87,-0.11),(1.49,-1.05),(-0.69,0.89),(-1.16,0.81),(-0.43,0.63),(-0.97,-0.30),(0.13,-0.26),(-1.43,0.95),(0.45,-0.40),(1.37,0.74)]
    edges = []
    for x, y in centers:
        edges.append([(j, 8*math.exp(-((u-x)**2+(v-y)**2)/2)/(2*math.pi)) for j, (u, v) in enumerate(observed) if (u-x)**2+(v-y)**2 <= 4])
    total = np.zeros(6); count = 0
    def visit(i, used, detected, weight):
        nonlocal count
        if i == 5:
            total[detected] += weight; count += 1
            return
        visit(i+1, used, detected, weight)
        for j, factor in edges[i]:
            if not (used >> j) & 1:
                visit(i+1, used | (1 << j), detected+1, weight*factor)
    visit(0, 0, 0, 1)
    p = total/total.sum()
    assert count == 310294 and abs(p[5]-.4896123900) < 1e-9
    return p


def inpainting(path):
    data = json.loads(path.read_text())
    idx = np.array(data['idx'])-1; y = np.array(data['y'])
    posterior_means, posterior_covs, logs = [], [], []
    for w, mean, precision in zip(data['weights'], data['means'], data['precision']):
        mean = np.array(mean); cov = np.linalg.inv(precision)
        obs_cov = cov[np.ix_(idx, idx)]+25*np.eye(8)
        gain = np.linalg.solve(obs_cov, cov[idx, :]).T
        posterior_means.append(mean+gain@(y-mean[idx]))
        posterior_covs.append(cov-gain@cov[idx, :])
        logs.append(math.log(w)+multivariate_normal.logpdf(y, mean[idx], obs_cov))
    weights = softmax(logs)
    means = np.array(posterior_means)[:, 3]
    sd = np.sqrt(np.array(posterior_covs)[:, 3, 3])
    tail = float(weights @ norm.sf(2.5, means, sd))
    assert abs(tail-.018736235127683267) < 1e-10
    return weights, means, sd, tail


def save_view(out, records, key, fig, name, caption, values, method, parameters):
    r = records[key]
    if not r.get('figure_upgrade'):
        assert not r['alt'], f'{key}: preserve existing alternate explicitly'
        shutil.copyfile(out/'plots'/f'{key}.webp', out/'plots'/f'{key}-alt.webp')
        r['alt'] = r['fig']
    fig.savefig(out/'plots'/f'{key}.webp', dpi=160, transparent=True, bbox_inches='tight', pad_inches=.15)
    plt.close(fig)
    r['fig'] = [name, caption]
    r['view'] = 'Mass & marginals'
    r['figure_upgrade'] = True
    r['figure_provenance'] = dict(method=method, parameters=parameters, seed=None,
        command='python generator/improve_figures.py --output dist',
        source_urls=[s['url'] for s in r['sources']],
        uncertainty='Exact finite sums or analytic formulas evaluated numerically; no Monte Carlo draws.' )
    (out/'figure-data').mkdir(exist_ok=True)
    (out/'figure-data'/f'{key}.json').write_text(json.dumps(dict(id=key, values=values, **r['figure_provenance']), ensure_ascii=False, indent=2)+'\n')
    r['figure_data'] = True


def bar_figure(labels, probabilities, title, log=False):
    fig, ax = plt.subplots(figsize=(6.2, 3.7), layout='constrained')
    ax.bar(labels, probabilities, color=[TEAL, INK, ORANGE, TEAL, INK, ORANGE][:len(labels)], width=.65)
    ax.set(ylabel='Probability', title=title)
    if log: ax.set_yscale('log'); ax.set_ylim(bottom=min(p for p in probabilities if p > 0)/2, top=1.5)
    else: ax.set_ylim(0, min(1.1, max(probabilities)*1.23))
    for i, p in enumerate(probabilities):
        ax.annotate(f'{100*p:.3g}%', (i, p), xytext=(0, 5), textcoords='offset points', ha='center', fontsize=9)
    return fig


def main(out):
    rows = json.loads((out/'catalog.json').read_text()); records = {r['id']: r for r in rows}
    states = list(s for s in permutations(range(3)) if all(i != s[i] for i in range(3)))
    assert len(states) == 2
    fig, axes = plt.subplots(1, 2, figsize=(6.2, 3.7), layout='constrained')
    for ax, s in zip(axes, states):
        a = np.eye(3, dtype=int)[list(s)]
        ax.imshow(a, cmap='Purples', vmin=0, vmax=1)
        for i, j in product(range(3), repeat=2): ax.text(j, i, '×' if i == j else str(a[i,j]), ha='center', va='center', color='white' if a[i,j] else '#364258', fontsize=17)
        ax.set(xticks=range(3), xticklabels=[1,2,3], yticks=range(3), yticklabels=[1,2,3], xlabel='Column', ylabel='Row', title='Probability = 1/2')
    save_view(out, records, 'aoki-forbidden-diagonal', fig, 'Exact probability mass',
        'Complete support of the 3 × 3 table with unit row and column sums and forbidden diagonal (×). Each admissible table has exactly half the conditional mass. Every 2 × 2 move is blocked; a three-row trade connects the two tables.',
        {'tables': [[int(v) for v in np.eye(3, dtype=int)[list(s)].ravel()] for s in states], 'probabilities':[.5,.5]}, 'Enumeration of all permutations satisfying structural zeros.', {'rows':3,'columns':3,'row_sums':[1,1,1],'column_sums':[1,1,1]})
    joint = pedigree()
    fig, ax = plt.subplots(figsize=(6.2,3.7), layout='constrained')
    im = ax.imshow(np.ma.masked_equal(joint,0), norm=LogNorm(vmin=1e-6,vmax=.5), cmap='viridis')
    for i, j in product(range(3), repeat=2): ax.text(j,i, f'{joint[i,j]:.3g}' if joint[i,j] else '0', ha='center',va='center',color='white' if 0 < joint[i,j] < .1 else '#364258',fontsize=12)
    ax.set(xticks=range(3),xticklabels=['aa','Aa','AA'],yticks=range(3),yticklabels=['aa','Aa','AA'],xlabel='Second parent',ylabel='First parent',title='Joint posterior of the two parental genotypes')
    fig.colorbar(im, ax=ax, label='Probability (log color scale)')
    save_view(out, records, 'fernandez-nuclear-family-35',fig,'Exact joint mass',
        'Parental genotype probabilities, exactly summing out the untyped child. The two exchanged AA/Aa modes each carry about 0.499999 mass; the Aa/Aa bridge has only 0.00000254313. Founder A frequency 0.75; 17 AA and 17 Aa observed offspring. White cells have zero mass; color uses a logarithmic scale.',
        {'joint_parent_mass':joint.tolist()},'Rational enumeration of 27 genotype triples; seven have positive mass.',{'founder_A_frequency':.75,'observed_AA':17,'observed_Aa':17,'untyped_children':1})
    heights, p = triangulations()
    fig = bar_figure([str(h) for h in heights],p,'Two orientations separated by low central mass',log=True)
    # Keep the 13-bin plot legible; exact values are in the downloadable table.
    for text in list(fig.axes[0].texts): text.remove()
    fig.axes[0].set_xlabel('Signed height difference at the middle of the path')
    save_view(out, records,'lattice-triangulations',fig,'Exact marginal',
        'Normalized midpoint-height marginal for the catalogue’s finite 1 × 12 triangulation instance at λ = 2. Integer dynamic programming sums all 2,704,156 paths with weight 2 to the total absolute path height (constant edge-length terms cancel). The logarithmic axis reveals suppressed central states. This finite instance illustrates the paper’s family; it is not a measured asymptotic mixing time.',
        {'height':heights,'probability':p.tolist()},'Integer dynamic programming and exact integer weights; floating-point normalization.',{'width':1,'height':12,'lambda':2})
    for key, counts, labels, title, caption, method, pars in [
        ('hexagon-matchings',hexagons(),['Perfect','Holes u, v','Other holes'],'Mass over perfect and near-perfect matchings',
         'Exact partition of all 463 equiprobable matchings on the k = 5 hexagon graph: one perfect matching, 32 with the two endpoint holes u,v, and 430 with other hole pairs. The categories are disjoint; the logarithmic axis preserves the small perfect-matching mass. k = 5 is a catalogue-selected finite example.', 'Recursive enumeration of all matchings with zero or two unmatched vertices.', {'hexagons':5,'vertices':32}),
        ('quadrangulation-orientations',orientations(),['Left sector','Central','Right sector'],'An exact hourglass in orientation space',
         'All 243 uniform 2-orientations of the reconstructed Q₆ graph, grouped into left (121), central (1), and right (121) sectors. Directed four-cycle enumeration reproduces the archived finite count. Transitions between sides pass through the central sector; the logarithmic axis shows its 1/243 mass. This is a finite illustration of the paper’s graph family.', 'Enumeration through directed four-cycle reversals; prescribed outdegrees are preserved.', {'n':6,'vertices':31,'edges':58})]:
        p = counts/counts.sum()
        save_view(out,records,key,bar_figure(labels,p,title,True),'Exact sector mass',caption,
                  {'labels':labels,'counts':counts.tolist(),'probability':p.tolist()},method,pars)
    p = associations()
    save_view(out,records,'jpda-five-by-sixteen',bar_figure([str(i) for i in range(6)],p,'Posterior number of detected targets'),'Exact marginal',
        'Probability that 0–5 targets have assigned detections, summing 310,294 valid partial one-to-one assignments. Uses the five centers and sixteen observations printed with Fig. 5, identity noise covariance, detection probability 0.8, clutter intensity 0.5 and squared gate radius 4. P(all five detected) = 0.48961239. This count marginal does not resolve individual association modes.',
        {'detected_targets':list(range(6)),'probability':p.tolist()},'Exhaustive weighted enumeration of gated injective partial assignments.',{'targets':5,'observations':16,'detection_probability':.8,'clutter_intensity':.5,'gate_squared_radius':4})
    input_path = ROOT/'generator/inputs/crafts-inpainting-highnoise-0.json'
    weights, means, sd, tail = inpainting(input_path)
    x = np.linspace(-10,10,2001); parts = weights[:,None]*norm.pdf(x[None,:],means[:,None],sd[:,None]); density=parts.sum(axis=0)
    assert abs(np.trapezoid(density,x)-1) < 1e-6
    fig, ax = plt.subplots(figsize=(6.2,3.7),layout='constrained')
    for i, part in enumerate(parts):ax.plot(x,part,'--',lw=1.2,label=f'Component {i+1}: {weights[i]:.2%}')
    ax.plot(x,density,c=TEAL,lw=2,label='Posterior marginal')
    ax.fill_between(x,0,density,where=x>2.5,color=ORANGE,alpha=.3)
    ax.axvline(2.5,color=ORANGE,lw=1)
    ax.set(xlabel='Unobserved fourth coordinate',ylabel='Normalized density',title=f'Analytic completion marginal · P(x₄ > 2.5) = {tail:.4%}')
    ax.legend(fontsize=8,frameon=False)
    save_view(out,records,'crafts-inpainting-highnoise-0',fig,'Analytic marginal',
        'Normalized Gaussian-mixture posterior marginal of the unobserved fourth coordinate. All other coordinates are integrated out. Curves show weighted component contributions and their sum; shading marks x₄ > 2.5, with probability 0.01873624. Uses the archived trial-0 measurements and frozen ground-truth covariance realization, noise SD 5. No MCMC draws or kernel-density estimate are used.',
        {'component_weights':weights.tolist(),'conditional_means':means.tolist(),'conditional_sd':sd.tolist(),'tail_probability':tail,'x':x.tolist(),'density':density.tolist()},
        'Closed-form Gaussian conditioning and mixture evidence normalization.',{'noise_sd':5,'trial':0,'input_sha256':hashlib.sha256(input_path.read_bytes()).hexdigest(),'input_generation_seed':0})
    # Replace the older split bar chart, preserving the starting tree as context.
    # These are archived empirical summaries, not newly certified probabilities.
    key='phylo-ds1'
    records[key]['reference_recipe']='generator/ds1_reference.py'
    if not records[key].get('figure_upgrade'): records[key]['alt']=None
    fig, ax=plt.subplots(figsize=(6.2,3.7),layout='constrained')
    p=np.array([.7901,.2099]);lo=np.array([.7719,1-.8208]);hi=np.array([.8208,1-.7719])
    ax.bar(['Split present','Split absent'],p,color=[TEAL,INK],width=.58)
    ax.errorbar([0,1],p,yerr=[p-lo,hi-p],fmt='none',ecolor='#293954',capsize=7,lw=1.5)
    ax.set(ylim=(0,1),ylabel='Empirical probability',title='Three-frog split · ten archived reference runs')
    save_view(out,records,key,fig,'Empirical split mass',
        'Mean split frequency across ten archived reference runs: 0.79010 present and 0.20990 absent. Error bars span the replicate range 0.7719–0.8208 (not a confidence interval). The split groups Eleutherodactylus cuneatus, Gastrophryne carolinensis and Nesomantis thomasseti. Uses all summarized topologies, not only the 95% credible set. This split is a basin proxy, not the probability of a particular tree.',
        {'present_mean':.7901,'present_range':[.7719,.8208],'reference_runs':10},
        'Replot of the ten-run weighted split audit documented with Whidden–Matsen DS1 references; each run is weighted equally.',
        {'taxa':27,'sites':1949,'substitution_model':'JC69','branch_prior':'Exponential(rate=10)','topology_prior':'uniform unrooted','reference_summary':'all weighted topologies; no 95% truncation'})
    uncertainty='Empirical archived reference, not exact. Whiskers show between-run range, not a confidence interval; shared bias is possible. No new sampling was performed.'
    records[key]['figure_provenance']['uncertainty']=uncertainty
    table=out/'figure-data'/f'{key}.json'
    receipt=json.loads(table.read_text());receipt['uncertainty']=uncertainty
    table.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
    (out/'catalog.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')))
    print('Updated eight lead figures; preserved seven diagnostics and the starting tree as alternates.')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'dist')
    main(parser.parse_args().output.resolve())
