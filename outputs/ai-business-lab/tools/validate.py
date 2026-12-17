"""Check the offline research snapshot and calculations with Python 3.9+. Use --integrity to verify each file hash. No web requests are made."""
from pathlib import Path
from urllib.parse import urlsplit
from datetime import date
from collections import Counter, defaultdict
import argparse, csv, hashlib, json, math, re, zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
R, O, S, V = [ROOT/x for x in ('research','opportunities','strategy','validation')]
ASOF = '2026-12-12'
weights = {'demand':25,'willingness':25,'acquisition':20,'differentiation':15,'feasibility':10,'maintenance':5}

def need(test, message):
    if not test:
        raise ValueError(message)

def records(path):
    with path.open(encoding='utf-8-sig',newline='') as fp:
        source = csv.DictReader(fp)
        cols = source.fieldnames
        need(bool(cols) and len(set(cols)) == len(cols), 'CSV Field Repeats or Missing'+path.name)
        rows = list(source)
    for index,record in enumerate(rows,2):
        need(None not in record and None not in record.values(), 'Incomplete CSV row %s/%d'%(path.name,index))
        for txt in record.values():
            if re.match(r'^[=+@\-\t\r]',txt):
                need(re.fullmatch(r'-\d+(\.\d+)?',txt),'Check formula-like text in %s/%d'%(path.name,index))
    return rows

def unique(rows, field):
    tmp = {x[field]:x for x in rows}
    need(len(tmp)==len(rows) and '' not in tmp,'Main Key Conflict'+field)
    return tmp

def canon(r):
    path = urlsplit(r['source_url']).path
    for pattern in (r'/t/[^/]+/(\d+)',r'/t/(\d+)',r'/comments/([^/]+)',r'/projects/[^/]+/([^/]+)'):
        key = re.search(pattern,path)
        if key:
            return r['source_name']+'/'+key[1].casefold()
    return r['source_url']

def evidence():
    ledger = [json.loads(l) for l in (R/'sources.jsonl').read_text(encoding='utf8').splitlines()]
    ids = unique(ledger,'source_id')
    unique(ledger,'source_key')
    demand = records(R/'raw_demand_signals.csv')
    rows = unique(demand,'demand_id')
    need(len(rows)==226 and len(ids)==381 and len(set(s['url']for s in ledger))==376,'Discrepancies from original page or source')
    need(set(rows)=={f'D{i:03d}' for i in range(1,227)},'D Numbering')
    need(set(ids)-set(rows)=={f'E{i:03d}' for i in range(1,156)},'E Numbering')
    proven=unique(records(R/'verification_log.csv'),'source_id')
    need(proven.keys()==ids.keys(),'Verification form coverage')
    for k,t in ids.items():
        trail=proven[k]
        need(trail['date_note']==t['date_note'] and trail['published']==(t['published'] or '') and trail['retrieved']==t['retrieved'],k+'Date records')
        if t['published']:need(bool(trail['date_fragment']),k+'Date original')
        if k!='E145':need(int(trail['reader_line'])==t['reader_line'],k+'Positioning records')
        u = urlsplit(t['url'])
        need(u.scheme=='https' and bool(u.hostname) and not u.username and not u.password,k+'Source Web site')
        need(t['record_type']==('demand' if k in rows else 'context'),k+'Type')
        need(all(t[m] for m in ['source_name','title','topics','date_note','source_type','excerpt','locator','evidence_summary','reliability','limitations','verification','query']),k+'Data to be filled')
        need(t['retrieved']==ASOF and t['reliability'] in {'A','B','C'},k+'Retrieving day or level')
        if t['published']:
            need(date.fromisoformat(t['published'])<=date.fromisoformat(t['retrieved']),k+'Date')
        if k!='E145':
            need(isinstance(t['reader_line'],int) and t['reader_line']>=0,k+'Position Line')
        need(not any(s in t['url'] for s in ('utm_source=','reqp=','search_id=')),k+'Tracking parameters')
        if 'surface_detail='in t['url']:need(k in ('E147','E148'),k+'Catalogue Link')
    for k,x in rows.items():
        t = ids[k]
        need(all(x[p].strip() for p in x if p!='published'),k+'Needs field missing')
        for field,alias in [('source_url','url'),('source_name','source_name'),('payment_code','payment_signal'),('payment_detail','payment_note'),('market','market'),('date_note','date_note'),('published','published'),('retrieved','retrieved'),('reliability','reliability'),('excerpt','excerpt'),('locator','locator'),('source_key','source_key')]:
            need((t[alias]or '')==x[field],k+'Field does not match'+field)
        need(t['topics']==[x['cluster_id']],k+'Main tasks are inconsistent')
    need(len({canon(r) for r in demand})==len(rows)==len({re.sub(r'\s+',' ',r['excerpt'].strip().casefold()) for r in demand}),'Repeat themes or repeat short summaries')
    need(Counter(x['reliability'] for x in demand)=={'B':205,'C':21},'Level')
    need(Counter(x['payment_code']for x in demand)=={'P':12,'W':8,'T':22,'I':50,'N':23,'?':111},'Number of categories of payments')
    need(Counter(x['market']for x in demand)=={'CN':28,'EN':138,'ZH':19,'UK':26,'US':6,'CA':4,'AU':3,'IT':1,'NL':1},'Area groups')
    need(sum(bool(x['published']) for x in demand)==150,'Date count')
    strict = [x for x in demand if x['reliability']=='B' and x['published'] and 'index timestamp' not in x['date_note'] and x['source_name']!='Freelancer']
    need(len(strict)==127 and strict==records(R/'strict_sample.csv'),'Strict sample')
    need(Counter(x['payment_code']for x in strict)=={'P':7,'W':4,'I':23,'N':7,'?':86},'Strict sample composition')
    log=records(R/'search_log.csv')
    need(len(unique(log,'query_id'))==339 and sum(int(q['returned_items'])==0 for q in log)==21,'Search Log')
    need(len(records(R/'open_failures.csv'))==34,'Access Log')
    meta,series=json.loads((R/'wdi_response.json').read_text(encoding='utf8'))
    geo=records(R/'regional_indicators.csv')
    need(meta['total']==len(series)==33 and len(unique(geo,'iso3'))==11,'WDI records')
    for x in geo:
        m=[y for y in series if y['date']==x['year']=='2025' and x['iso3']==y['countryiso3code']]
        need(len(m)==1 and m[0]['value']==float(x['gni_per_capita_ppp_current_international_dollars']) and x['series']==m[0]['indicator']['id'] and x['source_id']=='E145','WDI '+x['iso3'])
    print('Verified 381 records, 376 URLs, 226 signals, 127 strict samples and 11 regional values.')
    return ids,rows,set(x['demand_id']for x in strict)

def opportunity(ids,rows,strict):
    catalog=unique(records(O/'opportunity_database.csv'),'opportunity_id')
    clusters=unique(json.loads((R/'demand_clusters.json').read_text(encoding='utf8')),'cluster_id')
    test=unique(records(O/'sensitivity.csv'),'opportunity_id')
    need(len(catalog)==24 and catalog.keys()==clusters.keys()==test.keys(),'Direction Index (index timestamp)')
    union=[]; series=defaultdict(dict)
    for g,x in catalog.items():
        cluster=clusters[g]; group=[k for k in rows if rows[k]['cluster_id']==g]
        union+=group
        need(group==cluster['primary_signal_ids']==x['demand_ids'].split() and group,g+'Needs Map')
        need([k for k,t in ids.items() if t['record_type']=='context' and g in t['topics']]==cluster['secondary_sources'],g+'Map of information')
        n=Counter(rows[k]['payment_code']for k in group)
        need(all(v==n[q]for q,v in cluster['payment_mix'].items()),g+'Purchase classification')
        need(cluster['channels']==Counter(rows[k]['source_name']for k in group) and cluster['markets']==Counter(rows[k]['market']for k in group),g+'Channels or markets')
        b=[k for k in group if rows[k]['reliability']=='B']
        recent=sum(rows[k]['published']>='2024-01-01' for k in b)
        quantities=[len(group),len(b),len(set(group)&strict),recent,n['P'],n['W'],n['T']]
        need(quantities==[int(x[t]) for t in ('signals','core_signals','strict_signals','recent_core','self_reported_paid','explicit_willingness','tender_count')],g+'Summary')
        need(quantities[:3]==[cluster[a] for a in ['total_signals','core_signals','strict_signals']],g+'Aggregation')
        need(x['evidence_confidence'] and x['evidence_gap'],g+'Trustworthiness')
        scores=[]; used=set()
        for k,maximum in weights.items():
            s=int(x[k+'_score']); scores.append(s)
            refs=set(re.findall(r'\b[ED]\d{3}\b',x[k+'_reason']))
            need(0<=s<=maximum and refs and refs<=ids.keys(),g+'Rating'+k)
            used|=refs
        need(used==set(x['key_sources'].split()),g+'Reasons source')
        val=sum(scores)
        label='Set aside' if val<65 else ('More evidence needed' if val<80 else 'Prioritise a paid pilot')
        need(int(x['total'])==val and x['decision']==label,g+'Total or threshold')
        less=0
        if n['T']:less=min(max(0,scores[1]-12),3 if n['P']+n['W'] else 25)
        for name,value in [('base',val),('no_tenders',val-less),('free_substitute_pressure',val-(1 if scores[3]<9 else 3)),('recent_only_penalty',val-(5 if recent<3 else 3 if recent<5 else 0))]:
            need(int(test[g][name])==value,g+'Counter-fact results'+name)
            series[name][g]=(-value,-scores[1],-scores[0],g)
    need(Counter(union)==Counter(rows.keys()),'Group not covered or duplicated')
    for k,values in series.items():
        for i,g in enumerate(sorted(values,key=values.get),1):
            need(int(test[g]['rank_'+k])==i and (k!='base' or int(catalog[g]['rank'])==i),g+' Rank '+k)
    ranked=sorted(catalog,key=series['base'].get)
    need(ranked[:3]==['SKU','CERT','STORE'] and all(int(catalog[g]['total'])<80 for g in ranked) and sum(int(x['total'])>=65 for x in catalog.values())==10,'Candidature threshold')
    need(len(list((O/'detailed_reports').glob('*.md')))==10,'Number of topics')
    for g in ranked[:10]:
        p=O/catalog[g]['report'];body=p.read_text(encoding='utf8')
        need(re.findall(r'^## ([A-H])\s',body,re.M)==list('ABCDEFGH'),g+'A to H chapters')
        need(catalog[g]['total']+'/100' in body and all(f'[{k}](' in body for k in catalog[g]['demand_ids'].split()),g+'Title and source')
    fit=unique(records(R/'pilot_evidence_fit.csv'),'demand_id')
    need(len(fit)==52 and set(fit)=={k for k,r in rows.items() if r['cluster_id'] in ranked[:3]},'Review coverage')
    for k,x in fit.items():
        need(x['opportunity_id']==rows[k]['cluster_id'] and x['url']==ids[k]['url'] and x['payment_code']==rows[k]['payment_code'] and x['fit_code']in ('K','O','S') and x['justification'],k+'Delivery discounts')
    for g,K,T in zip(ranked,[5,10,1],[3,4,0]):
        core=[x for x in fit.values() if x['opportunity_id']==g and x['fit_code']=='K']
        need(len(core)==K and sum(t['payment_code']=='T'for t in core)==T and not any(t['payment_code'] in ('P','W') for t in core),g+'Compensatory payments')
    print('Verified 24 opportunities, 144 rationales, four rankings, ten reports and 52 task reviews.')
    return ranked

def financial(order,ids):
    # Recompute with rational numbers independently of the Decimal calculator.
    from fractions import Fraction as F
    raw=records(S/'scenario_inputs.csv')
    out=records(S/'financial_scenarios.csv')
    need(len(raw)==len(out)==30,'Number of scenarios')
    expected=[(i,j)for i in order[:10] for j in ['Downside','Base','Upside']]
    stated={}
    for (g,case),a,b in zip(expected,raw,out):
        need((g,case)==(a['opportunity_id'],a['scenario'])==(b['opportunity_id'],b['scenario']) and a['product']==b['product'],"The product and the scenario can't be misappropriated")
        need(set(a['fee_source_ids'].split())<=ids.keys(),g+'Source of rates')
        def n(key):return F(a[key])
        P=n('local_price')/n('local_per_gbp');w=n('owner_gbp_per_hour')
        q=n('new_payers');t=n('acquisition_minutes')
        d=n('delivery_minutes');h=n('support_minutes')
        cash=n('acquisition_cash_gbp')
        loss=n('refund_rate')+n('payment_rate')+n('platform_rate')
        fixedfee=n('payment_fixed_gbp')
        var=n('api_gbp')+n('variable_infra_gbp')
        nr=P-P*n('refund_rate')
        acquire=(cash+w*t/60)/q
        variable_time=(d+h+t/q)/60
        c0=P*(1-loss)-fixedfee-var-cash/q
        c=c0-w*variable_time
        gross=c+acquire
        ltv=gross+gross*n('expected_repeat_orders_12m')
        monthly=n('monthly_hosting_gbp')+n('other_fixed_gbp')
        op=monthly+n('monthly_upkeep_hours')*w
        dev=n('build_hours')*w+n('build_cash_gbp')
        full=op+dev/n('payback_months')
        capacity=math.floor((n('hours_cap_per_month')-n('monthly_upkeep_hours'))/variable_time)
        need(0<q<=n('prospects') and 0<=loss<1 and variable_time>0,g+'Input')
        def numreq(cost,m):return math.ceil(cost/m) if m>0 else 'No solution'
        fea='Feasible' if c>0 and c*capacity>=full else 'Infeasible'
        calc=[P,nr,fixedfee+n('payment_rate')*P,n('platform_rate')*P,n('api_gbp'),n('variable_infra_gbp'),d*w/60,h*w/60,cash/q,w*t/60/q,acquire,gross,100*gross/nr,ltv,ltv-acquire,c0,c,n('monthly_hosting_gbp'),op-monthly,monthly,op,dev,full-op,full,numreq(monthly,c0),numreq(op,c),numreq(full,c),variable_time,capacity,fea,math.floor((w*t/60+cash)/gross)+1 if gross>0 else 'No solution',P-c/(1-loss),c-w/2,c-acquire,c-P*(1-loss)/5,c0-variable_time*30]
        need(len(calc)==len(b)-3,'Number of financial fields')
        for name,z in zip(list(b)[3:],calc):
            if isinstance(z,(int,str)):
                need(str(z)==b[name],g+case+name)
            else:
                need(abs(z-F(b[name]))<=F(1,20000),g+case+name)
        if case=='Base':
            stated[g]=b
    channels=records(V/'channel_limits.csv')
    need(len(channels)==3,'Cost boundary')
    for row,g,cac,profit in zip(channels,order,(25,40,20),(10,20,4)):
        a=next(x for x in raw if x['opportunity_id']==g and x['scenario']=='Base')
        gp=F(stated[g]['gross_profit_gbp'])
        e=min(F(cac),gp-profit)
        allowed=(e*n('new_payers')-n('acquisition_cash_gbp'))*60/n('owner_gbp_per_hour')
        paid=n('new_payers')
        alt=n('prospects')*n('owner_gbp_per_hour')/4+n('acquisition_cash_gbp')
        need(row['opportunity_id']==g and F(row['ceiling_acquisition_minutes'])==allowed and F(row['ceiling_minutes_per_qualified_quote'])==allowed/n('prospects'),g+"We'll get a minute")
        need(abs(F(row['contribution_at_15min_per_quote_gbp'])-gp+alt/paid)<F(1,5000) and int(row['minimum_payers_at_15min'])==math.ceil(alt/e),g+'Slow Channel')
    print('Verified 30 scenarios, 36 financial outputs per scenario and three acquisition limits.')
    return stated

def workbook(base):
    with zipfile.ZipFile(S/'decision_model.xlsx') as z:
        need(z.testzip() is None,'Excel Compression Structure')
        sheets=ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')
        need([t.attrib['name'] for t in sheets]==['Decision','Inputs','Model'],'Excel Sheet')
        strs=[''.join(x.itertext())for x in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('{*}si')]
        tabs=[];count=0
        for i in (1,2,3):
            xml=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i))
            values={}
            for cell in xml.findall('.//{*}c'):
                addr=cell.attrib['r'];v=cell.find('{*}v');q=cell.find('{*}f')
                need(cell.get('t')!='e','Excel Error'+addr)
                if q is not None:
                    count+=1
                    need(v is not None and v.text is not None and '#REF!' not in (q.text or ''),'Excel Not calculated'+addr)
                if v is not None:values[addr]=strs[int(v.text)]if cell.get('t')=='s' else v.text
            if i==1:need(xml.find('.//{*}dataValidation') is not None,'Excel Scenario Selection')
            if i>1:need(xml.find('.//{*}pane')is not None,'Excel Header')
            tabs.append(values)
        front,control,result=tabs
        need(float(front['D4'])==2 and all(t['E4']=='Base'for t in tabs),'Excel Default scenario')
        for i,(g,b) in enumerate(base.items()):
            col=chr(68+i)
            need(control[col+'6']==g==result[col+'6'],g+'Excel Columns')
            for j,metric in enumerate(('price_gbp','cac_gbp','gross_margin_pct','ltv_12m_gbp','first_order_contribution_gbp','monthly_full_fixed_gbp','be_full_payers','capacity_payers_month','owner_hours_per_first_order','full_be_feasible')):
                val=front[chr(68+j)+str(i+7)]
                if b[metric] in ('No solution','Feasible','Infeasible'):
                    need(val==b[metric],g+'Working Book Status')
                else:
                    scale=100 if metric=='gross_margin_pct' else 1
                    need(abs(float(val)*scale-float(b[metric]))<.000051,g+' Excel '+metric)
        need([[int(float(front[c+str(r)])) for c in 'DEF']for r in (21,22,23)]==[[2,2,12],[17,18,63],[170,179,572]],'Target population of income')
        need(abs(float(front['J20'])-889.906667)<.0001,'Monthly balance of capacity')
        print('Verified three sheets, 100 base values and target customer counts.')

def links(ids):
    allowed={k:t['url'].replace('(','%28').replace(')','%29')for k,t in ids.items()}
    urls=set(allowed.values())
    counts=Counter(); refs=set()
    for p in ROOT.rglob('*.md'):
        body=p.read_text(encoding='utf8')
        need(not re.search(r'\{[a-z_]+\d*\.\d+[^}]*\}|turn\d+search\d+|[/]Users[/]|\ue200cite',body),'There are unsolved references or private paths in the body'+p.name)
        for title,u in re.findall(r'\[([^\[\]\n]+)\]\(([^)\n]+)\)',body):
            if u.startswith(('http://','https://')):
                need(u in urls,p.name+'Unencrypted address'+u)
                counts['external']+=1
                if re.match(r'^[DE]\d{3}',title):
                    k=title[:4];need(allowed.get(k)==u,p.name+'Wrong quote'+k)
                    if p.name=='evidence_index.md':refs.add(k)
            else:
                loc=(p.parent/u.split('#')[0]).resolve()
                need(ROOT in loc.parents and loc.exists(),p.name+'Invalid file'+u)
                counts['local']+=1
    need(refs==set(allowed),'Evidence Index Missing Pages (index timestamp)'+str(sorted(set(allowed)-refs)))
    print('Links verified offline. %d external references and %d local links.'%(counts['external'],counts['local']))

def integrity():
    files=(ROOT/'MANIFEST.sha256').read_text(encoding='utf8').splitlines()
    for row in files:
        digest,file=row.split('  ',1)
        t=(ROOT/file).resolve()
        need(ROOT in t.parents and t.is_file() and hashlib.sha256(t.read_bytes()).hexdigest()==digest,'File changed or missing'+file)
    print('Verified hashes for %d files.'%len(files))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--integrity',action='store_true')
    opt=parser.parse_args()
    ids,rows,strict=evidence()
    ranked=opportunity(ids,rows,strict)
    workbook(financial(ranked,ids))
    links(ids)
    if opt.integrity:integrity()
