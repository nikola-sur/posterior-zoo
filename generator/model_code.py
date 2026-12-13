"""Build the model-code/data tabs; inference runners stay out of the page UI."""
import hashlib
import json
from pathlib import Path
from generator.model_specifications import fingerprint
ROOT=Path(__file__).resolve().parents[1]
FORMATS=[('Stan','model.stan','data.json'),('Turing.jl','model_turing.jl','data_turing.jl'),('PyMC','model_pymc.py','data_pymc.py')]

def build(out=ROOT/'dist'):
    rows=json.loads((out/'catalog.json').read_text())
    approved=json.loads((ROOT/'generator/inputs/model-code-validation.json').read_text())
    result={}
    for r in rows:
        tabs=[]
        for framework,model,data in FORMATS:
            directory=ROOT/'generator/model_sources'/r['id']
            if framework=='Stan' and not (directory/data).exists():
                data='data_stan.py'
            a,b=directory/model,directory/data
            if not a.exists() or not b.exists():continue
            code,inputs=a.read_text(),b.read_text()
            digest=hashlib.sha256((code+'\0'+inputs).encode()).hexdigest()
            receipt=approved.get(r['id']+'/'+framework,{})
            if receipt.get('sha256')!=digest or not receipt.get('passed'):continue
            assert receipt['target_fingerprint']==fingerprint(r),r['id']
            tabs.append(dict(framework=framework,model_name=model,data_name=data,code=code,data=inputs))
        result[r['id']]=dict(target_fingerprint=fingerprint(r),implementations=tabs)
    (out/'model-code.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(f'{len(rows)} model-code sections; {sum(bool(r["implementations"]) for r in result.values())} entries with definitions; {sum(len(r["implementations"]) for r in result.values())} framework tabs.')

def validate(out,rows):
    result=json.loads((out/'model-code.json').read_text())
    assert set(result)=={r['id'] for r in rows}
    for r in rows:
        entry=result[r['id']];assert entry['target_fingerprint']==fingerprint(r)
        for tab in entry['implementations']:
            assert tab['framework'] in [x[0] for x in FORMATS]
            assert tab['code'].strip() and tab['data'].strip()
            source=out.parent/'generator/model_sources'/r['id']
            assert (source/tab['model_name']).read_text()==tab['code']
            assert (source/tab['data_name']).read_text()==tab['data']
            assert 'argparse' not in tab['code'] and '--draws' not in tab['code']
            assert 'samples.csv' not in tab['code']
    return ['model-code.json']

if __name__=='__main__':build()
