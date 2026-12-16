"""只读检索来源与需求。示例 python3 tools/lookup.py --topic SKU --fit K --format jsonl"""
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
    p.add_argument('ids',nargs='*',type=str.upper,help='编号，例如 D225 E146，可空格分隔')
    p.add_argument('--topic',type=str.upper,help='任务代号，如 STORE')
    p.add_argument('--market',type=str.upper,help='需求市场代码，如 CN。EN 与 ZH 代表地区未知')
    p.add_argument('--kind',choices=['demand','context'])
    p.add_argument('--pay',type=str.upper,choices=['P','W','I','N','T','?'])
    p.add_argument('--grade',type=str.upper,choices=['A','B','C'])
    p.add_argument('--fit',type=str.upper,choices=['K','O','S'],help='仅前三项。K 含核心动作，O 邻近，S 已有解法或价格反例')
    p.add_argument('--strict',action='store_true',help='仅严格子样本')
    p.add_argument('--contains',help='在原文短摘、译述、问题和付款说明中查词')
    p.add_argument('--format',choices=['text','jsonl'],default='text')
    opts=p.parse_args()
    docs=[json.loads(x)for x in (R/'sources.jsonl').read_text(encoding='utf8').splitlines()]
    demands={x['demand_id']:x for x in load_csv('raw_demand_signals.csv')}
    fits={x['demand_id']:x for x in load_csv('pilot_evidence_fit.csv')}
    strict={x['demand_id']for x in load_csv('strict_sample.csv')}
    missing=set(opts.ids)-{x['source_id']for x in docs}
    if missing:p.error('找不到编号 '+' '.join(sorted(missing)))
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
            print(k,' '.join(doc['topics']),doc['source_name'],doc['reliability'],dt,'检索',doc['retrieved'])
            print(doc['evidence_summary'])
            print('原文',doc['excerpt'],'（'+doc['locator']+'）')
            if d:print('付款',d['payment_code'],d['payment_detail'])
            if fit:print('贴合度',fit['reading'],fit['justification'])
            print('未核',doc['limitations'])
            print(doc['url']+'\n')
    print('匹配',n,'条',file=sys.stderr)
if __name__=='__main__':main()

