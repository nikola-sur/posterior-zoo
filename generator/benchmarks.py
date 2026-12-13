"""Export archived aggregate and per-seed results; never rescore or run samplers."""
import csv
import json
from pathlib import Path
from statistics import median
ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/'generator/inputs/benchmarks'
def read(name):
    return list(csv.DictReader((INPUT/name).open()))
def number(x):return None if x=='' else float(x)
def build(out):
    comparisons=read('pigeons-stan-comparisons.csv')
    # The legacy export already divided scores by 100, but retained this old unit label.
    for row in comparisons:
        if row['loss_unit']=='total variation times 100':row['loss_unit']='total variation (0–1)'
    originals=read('original-dimensions.csv')
    older=read('original-runs.csv');new=read('extension-runs.csv')
    catalog=json.loads((out/'catalog.json').read_text());byid={r['id']:r for r in catalog}
    result=[]
    for i,r in enumerate(comparisons):
        old=next((k for k,v in enumerate(originals,1) if v['catalog_id']==r['id'] and (v['parameterization'] or 'original')==r['configuration']),None)
        runs=[x for x in older if int(x['configuration'])==old] if old else [x for x in new if x['id']==r['id']]
        methods=['bridge','sharedmatch'] if old else ['pt','matched']
        seeds=[]
        for x in runs:
            seeds.append(dict(seed=int(x['seed']),method='Pigeons' if x['method']==methods[0] else 'NUTS',
                error=number(x['error']),cpu_seconds=number(x['cpu_s']),draws=int(x['draws']),
                estimate=json.loads(x['estimate']),divergences=number(x.get('divergences','')),
                depth_limit_hits=number(x.get('max_depth_hits',x.get('depth_limit_hits','')))))
        assert len(seeds)==8,(r['id'],old,len(seeds))
        for method,column in [('Pigeons','pigeons'),('NUTS','stan')]:
            arm=[s for s in seeds if s['method']==method]
            assert len(arm)==4 and len({s['seed'] for s in arm})==4
            assert abs(median(s['cpu_seconds'] for s in arm)-float(r[column+'_cpu']))<1e-6
            errors=[s['error'] for s in arm if s['error'] is not None]
            if r[column+'_error']!='':assert abs(median(errors)-float(r[column+'_error']))<1e-9
        p=number(r['pigeons_error']);n=number(r['stan_error'])
        reference=json.loads(r['reference']) if r['reference'] else None
        decision='No scored reference' if p is None or n is None else 'Numerical tie' if abs(p-n)<=1e-12 else 'Different point estimates'
        result.append(dict(key=str(i+1),id=r['id'],title=byid[r['id']]['title'],area=byid[r['id']]['areas'][0],
            configuration=r['configuration'],dimension=r['dimension'],estimand=r['estimand'],reference=reference,
            reference_note=r['reference_note'],limitations=byid[r['id']]['caveat'],reference_context=byid[r['id']]['reference'],
            loss_unit=r['loss_unit'],pigeons_error=p,nuts_error=n,pigeons_cpu=float(r['pigeons_cpu']),nuts_cpu=float(r['stan_cpu']),
            cpu_ratio=float(r['stan_over_pigeons_cpu']),comparison_status=decision,seeds=seeds))
    coverage=read('pigeons-stan-160-models.csv')
    summary=dict(catalogue_entries=len(catalog),paired_entries=sum(r['paired']=='yes' for r in coverage),nuts_targets=len({r['id'] for r in result}),
        configurations=len(result),scored_configurations=sum(r['reference'] is not None for r in result),
        numerical_ties=sum(r['comparison_status']=='Numerical tie' for r in result),
        timing='NUTS includes warmup and sampling; Pigeons includes all replicas and adaptation in a warm Julia process. Compilation, process startup and the extra calibration pilot are excluded. Calibration is approximate: inspect realized CPU ratios.',
        interpretation='Four seeds per arm. Seed ranges are not confidence intervals. Error units and reference quality vary by target; errors must not be pooled across rows. A numerical tie can mean both methods miss the same mass. No statistical superiority or universal sampler ranking is established.',
        software={'Pigeons.jl':'0.4.10','CmdStan':'2.37.0','BridgeStan':'2.7.0','Julia':'1.10.10'},
        provenance='Frozen numerical summaries of the local handoff archive. No new runs or revised scores in this release.')
    (out/'benchmarks.json').write_text(json.dumps(dict(summary=summary,comparisons=result),ensure_ascii=False,separators=(',',':')))
    for r in catalog:r['benchmark_count']=sum(c['id']==r['id'] for c in result)
    (out/'catalog.json').write_text(json.dumps(catalog,ensure_ascii=False,separators=(',',':')))
    # Preserve the original numeric export for external analysis.
    with (out/'benchmark-comparisons.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(comparisons[0]),lineterminator='\n');writer.writeheader();writer.writerows(comparisons)
    print(json.dumps(summary,indent=2))
if __name__=='__main__':build(ROOT/'dist')
