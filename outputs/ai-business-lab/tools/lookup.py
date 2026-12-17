"""Search the offline source and demand registers. Example: python3 tools/lookup.py --topic SKU --fit K --format jsonl"""
import argparse
import csv
import json
from pathlib import Path
import sys
R = Path(__file__).resolve().parents[1]/'research'
def load_csv(name):
    with (R/name).open(encoding='utf-8-sig',newline='') as fp:
        return list(csv.DictReader(fp))
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('ids',nargs='*',type=str.upper,help='Numbering, for example D225 E146, space-separated')
    p.add_argument('--topic',type=str.upper,help='Task code, like STORE')
    p.add_argument('--market',type=str.upper,help='Demand market code such as CN. EN and ZH mean location unknown.')
    p.add_argument('--kind',choices=['demand','context'])
    p.add_argument('--pay',type=str.upper,choices=['P','W','I','N','T','?'])
    p.add_argument('--grade',type=str.upper,choices=['A','B','C'])
    p.add_argument('--fit',type=str.upper,choices=['K','O','S'],help='Top three only. K = core task, O = adjacent task, S = solved or pricing counterexample.')
    p.add_argument('--strict',action='store_true',help='Strict subsamples only')
    p.add_argument('--contains',help='Checked in original extracts, translations, questions and payment statements')
    p.add_argument('--format',choices=['text','jsonl'],default='text')
    opts=p.parse_args()
    docs=[json.loads(x)for x in (R/'sources.jsonl').read_text(encoding='utf8').splitlines()]
    demands={x['demand_id']:x for x in load_csv('raw_demand_signals.csv')}
    fits={x['demand_id']:x for x in load_csv('pilot_evidence_fit.csv')}
    strict={x['demand_id']for x in load_csv('strict_sample.csv')}
    missing=set(opts.ids)-{x['source_id']for x in docs}
    if missing:p.error('Unknown source ID '+' '.join(sorted(missing)))
    n=0
    for doc in docs:
        k=doc['source_id']; d=demands.get(k,{}); fit=fits.get(k,{})
        if opts.ids and k not in opts.ids:continue
        if opts.topic and opts.topic not in doc['topics']:continue
        if opts.market and opts.market!=d.get('market'):continue
        if opts.kind and opts.kind!=doc['record_type']:continue
        if opts.pay and opts.pay!=d.get('payment_code'):continue
        if opts.grade and opts.grade!=doc['reliability']:continue
        if opts.fit and opts.fit!=fit.get('fit_code'):continue
        if opts.strict and k not in strict:continue
        region='\n'.join(str(x)for item in (doc,d,fit)for key,x in item.items() if key not in ('query','url','source_url'))
        if opts.contains and opts.contains.casefold() not in region.casefold():continue
        n+=1
        if opts.format=='jsonl':
            print(json.dumps({'source':doc,'demand':d or None,'fit':fit or None,'in_strict_sample':k in strict},ensure_ascii=False))
        else:
            dt=(doc['published']+' · ' if doc['published']else '')+doc['date_note']
            print(k,' '.join(doc['topics']),doc['source_name'],doc['reliability'],dt,'Retrieve',doc['retrieved'])
            print(doc['evidence_summary'])
            print('Original',doc['excerpt'],'（'+doc['locator']+'）')
            if d:print('Payments',d['payment_code'],d['payment_detail'])
            if fit:print('Adhesiveness',fit['reading'],fit['justification'])
            print('Unapproved',doc['limitations'])
            print(doc['url']+'\n')
    print('Match',n,'Article',file=sys.stderr)
if __name__=='__main__':main()

