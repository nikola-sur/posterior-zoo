"""Apply reviewed corrections and export the entry-by-entry audit trail.

The review covers citation identity, internal scientific consistency and selected
independent numerical checks. It is not full scientific replication of 160 cases.
"""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
FIELDS=('id','paper','doi','year','kind','dim','status','instance','reference','evidence','caveat','fig','alt','sources','citation_note','citation_text')

def fingerprint(row):
    return hashlib.sha256(json.dumps({k:row.get(k) for k in FIELDS},ensure_ascii=False,sort_keys=True).encode()).hexdigest()


def build(out):
    read=lambda name:json.loads((ROOT/'generator/inputs'/name).read_text())
    notes=read('catalogue-review-notes.json');changes=read('catalogue-corrections.json')
    citations=read('citation-audit.json');maths=read('independent-math-results.json')
    references=read('entry-audits.json')
    rows=json.loads((out/'catalog.json').read_text())
    assert set(notes)=={r['id'] for r in rows}
    audits=[]
    for row in rows:
        key=row['id'];row.update(changes.get(key,{}))
        citation=citations.get(row['doi'].lower() if row['doi'] else key,{})
        names=[x for x in citation.get('authors',[]) if x]
        authors=', '.join(names[:3])+(' et al.' if len(names)>3 else '')
        row['citation_text']=(authors+'. ' if authors else '')+row['paper']+(f" ({row['year']}). " if row.get('year') else '. ')+(('https://doi.org/'+row['doi']) if row['doi'] else citation.get('provider',''))
        record=dict(id=key,title=row['title'],date='2026-12-13',
            citation_status='Identity checked' if citation.get('status')=='retrieved' else 'Unresolved',
            citation_source=citation.get('provider',''),
            numerical_status=('Independent calculation passed' if key in maths else
                              'Reference regression passed' if key in references else 'Not independently recomputed'),
            review_note=notes[key],remaining_limitations=row['caveat'],
            corrected_fields=list(changes.get(key,{})),
            scope='Citation identity and editorial consistency reviewed. Full scientific replication, every source claim and global reference convergence are not certified.',
            content_sha256=fingerprint(row))
        if key in maths:record['numerical_check']=maths[key]
        row['catalogue_audit']={k:record[k] for k in ('date','citation_status','numerical_status','review_note','scope')}
        audits.append(record)
    scope=('Assistant-conducted review of all 160 catalogue records, independent of the original catalogue verdicts. '
           'Primary registry/publisher citation checks, manual target/figure/reference consistency review, '
           'eight separately implemented mathematical calculations and ten reference regressions. '
           'This is not external peer review or a full source-to-code replication of every entry. '
           'No new sampler runs. Unrecomputed claims and remaining limitations are retained per entry.')
    summary=dict(date='2026-12-13',entries=len(rows),scope=scope,
                 corrected_entries=len(changes),citation_counts=dict(Counter(r['citation_status'] for r in audits)),
                 numerical_counts=dict(Counter(r['numerical_status'] for r in audits)),
                 catalogue_status_counts=dict(Counter(r['status'] for r in rows)))
    (out/'catalog.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')))
    (out/'catalogue-audit.json').write_text(json.dumps(dict(summary=summary,entries=audits),ensure_ascii=False,indent=2)+'\n')
    columns=['id','title','date','citation_status','numerical_status','review_note','remaining_limitations','citation_source','corrected_fields','scope']
    with (out/'catalogue-audit.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=columns);writer.writeheader()
        for record in audits:
            value={k:record[k] for k in columns};value['corrected_fields']='; '.join(value['corrected_fields']);writer.writerow(value)
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,default=ROOT/'dist')
    build(parser.parse_args().output.resolve())
