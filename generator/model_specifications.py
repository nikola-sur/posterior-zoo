"""Build public mathematical explanations; internal review records are never read."""
import argparse
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def fingerprint(row):
    return hashlib.sha256(json.dumps({k:row.get(k) for k in ['id','instance','kind','fig','alt']},sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def build(out):
    rows=json.loads((out/'catalog.json').read_text())
    specs=json.loads((ROOT/'generator/inputs/model-specifications.json').read_text())
    intros=json.loads((ROOT/'generator/inputs/model-introductions.json').read_text())
    assert set(specs)==set(intros)=={r['id'] for r in rows}
    result={}
    for r in rows:
        s=specs[r['id']]
        assert all(s[k] for k in ['parameters','notation','data']) and (s['model'] or s['target'])
        assert len(intros[r['id']])>100
        for formula in [s['parameters'],*s['model'],*s['prior'],*s['target']]:
            assert not any(ord(c)<32 for c in formula),r['id']
        guide=r['fig'][1]
        # Interpret the highlighted scientific quantity before technical captions.
        guides={
            'neal-funnel-ten':'The horizontal axis controls scale and the vertical axis shows one of the nine coordinates. The narrow neck on the left and wide opening on the right are two parts of the same distribution; each dot is an independent draw.',
            'vehtari-eight-schools-centered':'The curve shows uncertainty about the between-school standard deviation after averaging over the school effects and population mean. Values near zero mean the schools may have very similar effects; they also create the narrow part of the centered posterior.',
            'yao-flower-six':'The six petals are equally likely directions. The low-density gaps between petals are barriers to moving around the origin. The alternate radial plot averages over direction rather than fixing an angle.',
            'multinest-two-shells-10d':'The two rings are a slice through ten-dimensional shells, with eight coordinates held at zero. They are not the marginal distribution of the plotted coordinates; the alternate projected draws illustrate that difference.',
            'hexagon-matchings':'The bars group all matchings by the unmatched vertices. The perfect matching is only one of 463 equally likely states. The logarithmic axis keeps that small probability visible next to the much larger near-perfect groups.',
            'aoki-forbidden-diagonal':'The two displayed tables are the complete support, with probability one half each. Crosses mark forbidden diagonal cells. The obstacle is not uncertainty about their weights: it is that ordinary 2×2 moves cannot connect them.',
            'physics-potts-cw4':'The count marginal asks how many sites have one named color. The majority bar instead combines all four mutually exclusive possibilities for a color to occupy more than half the sites. Neither plot is a trace of a sampler.',
            'fernandez-nuclear-family-35':'Each cell is a pair of parental genotypes. The two large off-diagonal cells exchange the parents and have equal mass; the tiny central bridge is visible because color is on a logarithmic scale.',
            'crafts-inpainting-highnoise-0':'The curves show the posterior density of one missing coordinate, with the other coordinates integrated out. Component curves add to the total. The shaded tail is a probability that can be calculated analytically, so it provides a direct check on sampling.',
            'edge-triangle-seven':'The horizontal axis counts edges, combining all labeled graphs with that count. Sparse and dense regions have substantial probability, while the logarithmic axis reveals the much less likely intermediate counts.',
            'jpda-five-by-sixteen':'The bars show how many of the five targets received a detection, after summing over every valid assignment. Different identity assignments can fall in the same bar, so agreement on this count alone does not prove all assignments were explored.',
        }
        guide=guides.get(r['id'],guide)
        result[r['id']]={**s,'introduction':intros[r['id']],'figure_guide':guide,'instance':r['instance'],'source_fingerprint':fingerprint(r)}
    (out/'model-specifications.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(f'{len(result)} mathematical specifications and introductions generated')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'dist');build(p.parse_args().output)
