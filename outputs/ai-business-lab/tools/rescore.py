"""Recompute groups, ranks and sensitivity using new evidence and manual scores. The default is read-only. Supply a new directory to --out."""
import argparse, csv, json, re, sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
sys.dont_write_bytecode=True
from validate import ROOT, records, unique, canon, weights, need

def dump(path,items):
    with path.open('x',encoding='utf-8-sig',newline='') as fp:
        csvout=csv.DictWriter(fp,fieldnames=list(items[0]),lineterminator='\n')
        csvout.writeheader()
        csvout.writerows(items)

def refresh(project,cutoff):
    project=Path(project)
    date.fromisoformat(cutoff)
    folder=project/'research'
    ledger=unique([json.loads(v) for v in (folder/'sources.jsonl').read_text(encoding='utf8').splitlines() if v.strip()],'source_id')
    signals=records(folder/'raw_demand_signals.csv')
    raw=unique(signals,'demand_id')
    db=unique(records(project/'opportunities'/'opportunity_database.csv'),'opportunity_id')
    need(signals and db,'Lack of demand or rating')
    need({r['cluster_id'] for r in signals}==set(db),'Existence of an empty task force or unknown task number')
    need(len({canon(x) for x in signals})==len(signals),'The same theme number or commission was found. Check for repetitions first')
    need(len({re.sub(r'\s+',' ',x['excerpt'].strip().casefold())for x in signals})==len(signals),'Please check out the originals')
    need({k for k,v in ledger.items()if v['record_type']=='demand'}==set(raw),'The requirement entry does not match the D account')
    unique(ledger.values(),'source_key')
    for k,e in ledger.items():
        need(re.fullmatch(r'[DE]\d{3,}',k) and (e['record_type']==('demand' if k.startswith('D') else 'context')),k+'Type or number of information')
        u=urlsplit(e['url'])
        need(u.scheme=='https' and bool(u.hostname) and not u.username and not u.password,k+'Open source link required')
        dt=date.fromisoformat(e['retrieved'])
        if e.get('published'):need(date.fromisoformat(e['published'])<=dt,k+'Source later than Retrieving Day')
        need(all(e.get(f)for f in ('title','topics','source_name','excerpt','date_note','locator','evidence_summary','limitations','reliability')),k+'Missing evidence field')
        if k in raw:
            s=raw[k]
            need(all(v.strip()for f,v in s.items()if f!='published'),k+'Needs Table Missing Fields')
            need(s['reliability'] in ('A','B','C') and s['payment_code'] in ('P','W','T','I','N','?'),k+'Level or payment code')
            need(e['topics']==[s['cluster_id']],k+'Inconsistent themes')
            for a,b in [('url','source_url'),('payment_signal','payment_code'),('payment_note','payment_detail'),('market','market'),('excerpt','excerpt'),('reliability','reliability'),('published','published'),('source_key','source_key'),('source_name','source_name'),('retrieved','retrieved'),('date_note','date_note'),('locator','locator')]:
                need((e.get(a) or '')==s[b],k+'Account fields are not consistent'+b)
    strict=[s for s in signals if s['reliability']=='B' and s['published'] and 'index timestamp' not in s['date_note'] and s['source_name']!='Freelancer']
    stress={};clusters={};queue={}
    for code,row in db.items():
        need(bool(re.fullmatch(r'[A-Z0-9_]+',code)),code+'Codes need to be capitalised in English or numbers')
        need(all(row[k].strip() for k in ('name','proposition','target_segment','market','form','evidence_confidence','evidence_gap')),code+'Lack of manual judgement')
        dims=[];sources=[]
        for k,maximum in weights.items():
            score=int(row[k+'_score'])
            mentions=re.findall(r'\b[DE]\d{3,}\b',row[k+'_reason'])
            need(0<=score<=maximum and mentions and set(mentions)<=ledger.keys(),code+'Check score or quote'+k)
            dims.append(score);sources.extend(mentions)
        relevant=[s for s in signals if s['cluster_id']==code]
        keys=[s['demand_id'] for s in relevant]
        need(set(keys)&set(sources),code+'Rating does not refer to the needs of this group')
        count=Counter(s['payment_code']for s in relevant)
        b=sum(s['reliability']=='B' for s in relevant)
        strict_n=sum(s['cluster_id']==code for s in strict)
        recent=sum(s['reliability']=='B' and s['published']>=cutoff for s in relevant)
        n=len(keys);total=sum(dims)
        cats='More evidence needed' if total>=65 else 'Set aside'
        if total>=80:cats='Prioritise a paid pilot'
        stop=total>=80 and row['evidence_confidence'] not in ('High','Moderately high')
        queue[code]=dict(opportunity_id=code,prior_rank=row['rank'],prior_total=row['total'],new_rank='',new_total=total,
            added_ids=' '.join(sorted(set(keys)-set(row['demand_ids'].split()))),
            removed_ids=' '.join(sorted(set(row['demand_ids'].split())-set(keys))),
            recent_since=cutoff,review='Insufficient evidence, defer priority' if stop else 'Manual review scores, payees and reverse examples',prior_report=row['report'])
        row.update(signals=n,core_signals=b,strict_signals=strict_n,recent_core=recent,self_reported_paid=count['P'],explicit_willingness=count['W'],tender_count=count['T'],total=total,decision=cats,demand_ids=' '.join(keys),key_sources=' '.join(dict.fromkeys(sources)),report='')
        excess=max(0,dims[1]-12)
        penalty=(min(3,excess) if count['P']+count['W'] else excess) if count['T'] else 0
        stress[code]=dict(opportunity_id=code,base=total,no_tenders=total-penalty,
                     recent_only_penalty=total-(5 if recent<3 else 3 if recent<5 else 0),
                     free_substitute_pressure=total-(3 if dims[3]>=9 else 1),n_core=b,n_strict=strict_n,n_recent=recent)
        clusters[code]=dict(cluster_id=code,cluster_name=row['name'],shared_job=row['proposition'],user_segment=row['target_segment'],partial_fit=row['evidence_gap'],total_signals=n,core_signals=b,strict_signals=strict_n,primary_signal_ids=keys,secondary_sources=[k for k,s in ledger.items() if s['record_type']=='context'and code in s['topics']],payment_mix={k:count[k]for k in ['P','W','T','I','N','?']},markets=dict(Counter(s['market'] for s in relevant)),channels=dict(Counter(s['source_name']for s in relevant)))
    for name in ('base','no_tenders','recent_only_penalty','free_substitute_pressure'):
        ordered=sorted(db,key=lambda k:(-stress[k][name],-int(db[k]['willingness_score']),-int(db[k]['demand_score']),k))
        for rank,k in enumerate(ordered,1):
            stress[k]['rank_'+name]=rank
            if name=='base':
                db[k]['rank']=rank;queue[k]['new_rank']=rank
    order=sorted(db,key=lambda k:db[k]['rank'])
    return ledger,signals,strict,[clusters[k]for k in order],[db[k]for k in order],[stress[k]for k in order],[queue[k]for k in order]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project',type=Path,default=ROOT,help='Source directory with research and opportunites')
    parser.add_argument('--recent-since',default='2024-01-01',help='Lower limit of absolute date for immediate period, default consistent with original study')
    parser.add_argument('--out',type=Path,help='Only create new directories that do not yet exist')
    args=parser.parse_args()
    ledger,signals,strict,clusters,ranked,stress,queue=refresh(args.project,args.recent_since)
    print(len(signals),'Article requirements',len(strict),'A strict sample',len(ranked),'Direction')
    for r in ranked:
        print(r['rank'],r['opportunity_id'],r['name'],r['total'],r['decision'],r['evidence_confidence'])
    if args.out:
        out=args.out
        if out.exists():raise SystemExit('Targets exist, not covered. Please use the new directory')
        out.mkdir(parents=True,exist_ok=False)
        r=out/'research';o=out/'opportunities'
        r.mkdir();o.mkdir()
        (r/'sources.jsonl').write_text(''.join(json.dumps(t,ensure_ascii=False)+'\n' for t in ledger.values()),encoding='utf8')
        dump(r/'raw_demand_signals.csv',signals)
        with (r/'strict_sample.csv').open('x',encoding='utf-8-sig',newline='') as f:
            wr=csv.DictWriter(f,fieldnames=list(signals[0]),lineterminator='\n')
            wr.writeheader();wr.writerows(strict)
        (r/'demand_clusters.json').write_text(json.dumps(clusters,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
        dump(o/'opportunity_database.csv',ranked);dump(o/'sensitivity.csv',stress);dump(o/'review_queue.csv',queue)
        print('Wrote a new data directory. Review each item in review_queue.csv before writing a report.')
if __name__=='__main__':main()

