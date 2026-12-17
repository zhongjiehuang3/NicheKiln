"""离线核查本次研究快照和计算。不会拉取在线内容，也不检查网站是否仍可访问。
Python 3.9+，不需要第三方包。--integrity 额外校验交付清单中每个原始文件的摘要。
"""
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
        need(bool(cols) and len(set(cols)) == len(cols), 'CSV 字段重复或缺失 '+path.name)
        rows = list(source)
    for index,record in enumerate(rows,2):
        need(None not in record and None not in record.values(), 'CSV 行列不完整 %s/%d'%(path.name,index))
        for txt in record.values():
            if re.match(r'^[=+@\-\t\r]',txt):
                need(re.fullmatch(r'-\d+(\.\d+)?',txt),'检查公式型文本 %s/%d'%(path.name,index))
    return rows

def unique(rows, field):
    tmp = {x[field]:x for x in rows}
    need(len(tmp)==len(rows) and '' not in tmp,'主键冲突 '+field)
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
    need(len(rows)==226 and len(ids)==381 and len(set(s['url']for s in ledger))==376,'原页数或来源数偏离快照')
    need(set(rows)=={f'D{i:03d}' for i in range(1,227)},'D 编号')
    need(set(ids)-set(rows)=={f'E{i:03d}' for i in range(1,156)},'E 编号')
    proven=unique(records(R/'verification_log.csv'),'source_id')
    need(proven.keys()==ids.keys(),'核查表覆盖')
    for k,t in ids.items():
        trail=proven[k]
        need(trail['date_note']==t['date_note'] and trail['published']==(t['published'] or '') and trail['retrieved']==t['retrieved'],k+' 日期记录')
        if t['published']:need(bool(trail['date_fragment']),k+' 日期原文')
        if k!='E145':need(int(trail['reader_line'])==t['reader_line'],k+' 定位记录')
        u = urlsplit(t['url'])
        need(u.scheme=='https' and bool(u.hostname) and not u.username and not u.password,k+' 来源网址')
        need(t['record_type']==('demand' if k in rows else 'context'),k+' 类型')
        need(all(t[m] for m in ['source_name','title','topics','date_note','source_type','excerpt','locator','evidence_summary','reliability','limitations','verification','query']),k+' 必填资料')
        need(t['retrieved']==ASOF and t['reliability'] in {'A','B','C'},k+' 检索日或等级')
        if t['published']:
            need(date.fromisoformat(t['published'])<=date.fromisoformat(t['retrieved']),k+' 日期')
        if k!='E145':
            need(isinstance(t['reader_line'],int) and t['reader_line']>=0,k+' 定位行')
        need(not any(s in t['url'] for s in ('utm_source=','reqp=','search_id=')),k+' 跟踪参数')
        if 'surface_detail='in t['url']:need(k in ('E147','E148'),k+' 分类链接')
    for k,x in rows.items():
        t = ids[k]
        need(all(x[p].strip() for p in x if p!='published'),k+' 需求字段缺失')
        for field,alias in [('source_url','url'),('source_name','source_name'),('payment_code','payment_signal'),('payment_detail','payment_note'),('market','market'),('date_note','date_note'),('published','published'),('retrieved','retrieved'),('reliability','reliability'),('excerpt','excerpt'),('locator','locator'),('source_key','source_key')]:
            need((t[alias]or '')==x[field],k+' 字段不匹配 '+field)
        need(t['topics']==[x['cluster_id']],k+' 主任务不一致')
    need(len({canon(r) for r in demand})==len(rows)==len({re.sub(r'\s+',' ',r['excerpt'].strip().casefold()) for r in demand}),'重复主题或重复短摘')
    need(Counter(x['reliability'] for x in demand)=={'B':205,'C':21},'等级数')
    need(Counter(x['payment_code']for x in demand)=={'P':12,'W':8,'T':22,'I':50,'N':23,'?':111},'付款类别数')
    need(Counter(x['market']for x in demand)=={'CN':28,'EN':138,'ZH':19,'UK':26,'US':6,'CA':4,'AU':3,'IT':1,'NL':1},'地区分组')
    need(sum(bool(x['published']) for x in demand)==150,'日期计数')
    strict = [x for x in demand if x['reliability']=='B' and x['published'] and '索引' not in x['date_note'] and x['source_name']!='Freelancer']
    need(len(strict)==127 and strict==records(R/'strict_sample.csv'),'严格样本')
    need(Counter(x['payment_code']for x in strict)=={'P':7,'W':4,'I':23,'N':7,'?':86},'严格样本构成')
    log=records(R/'search_log.csv')
    need(len(unique(log,'query_id'))==339 and sum(int(q['returned_items'])==0 for q in log)==21,'检索日志')
    need(len(records(R/'open_failures.csv'))==34,'访问日志')
    meta,series=json.loads((R/'wdi_response.json').read_text(encoding='utf8'))
    geo=records(R/'regional_indicators.csv')
    need(meta['total']==len(series)==33 and len(unique(geo,'iso3'))==11,'WDI 记录数')
    for x in geo:
        m=[y for y in series if y['date']==x['year']=='2025' and x['iso3']==y['countryiso3code']]
        need(len(m)==1 and m[0]['value']==float(x['gni_per_capita_ppp_current_international_dollars']) and x['series']==m[0]['indicator']['id'] and x['source_id']=='E145','WDI '+x['iso3'])
    print('来源和需求通过。381 条记录，376 个网址，226 条需求，127 条严格样本，11 项地区值。')
    return ids,rows,set(x['demand_id']for x in strict)

def opportunity(ids,rows,strict):
    catalog=unique(records(O/'opportunity_database.csv'),'opportunity_id')
    clusters=unique(json.loads((R/'demand_clusters.json').read_text(encoding='utf8')),'cluster_id')
    test=unique(records(O/'sensitivity.csv'),'opportunity_id')
    need(len(catalog)==24 and catalog.keys()==clusters.keys()==test.keys(),'方向索引')
    union=[]; series=defaultdict(dict)
    for g,x in catalog.items():
        cluster=clusters[g]; group=[k for k in rows if rows[k]['cluster_id']==g]
        union+=group
        need(group==cluster['primary_signal_ids']==x['demand_ids'].split() and group,g+' 需求映射')
        need([k for k,t in ids.items() if t['record_type']=='context' and g in t['topics']]==cluster['secondary_sources'],g+' 资料映射')
        n=Counter(rows[k]['payment_code']for k in group)
        need(all(v==n[q]for q,v in cluster['payment_mix'].items()),g+' 购买分类')
        need(cluster['channels']==Counter(rows[k]['source_name']for k in group) and cluster['markets']==Counter(rows[k]['market']for k in group),g+' 渠道或市场')
        b=[k for k in group if rows[k]['reliability']=='B']
        recent=sum(rows[k]['published']>='2024-01-01' for k in b)
        quantities=[len(group),len(b),len(set(group)&strict),recent,n['P'],n['W'],n['T']]
        need(quantities==[int(x[t]) for t in ('signals','core_signals','strict_signals','recent_core','self_reported_paid','explicit_willingness','tender_count')],g+' 汇总')
        need(quantities[:3]==[cluster[a] for a in ['total_signals','core_signals','strict_signals']],g+' 聚合')
        need(x['evidence_confidence'] and x['evidence_gap'],g+' 可信度')
        scores=[]; used=set()
        for k,maximum in weights.items():
            s=int(x[k+'_score']); scores.append(s)
            refs=set(re.findall(r'\b[ED]\d{3}\b',x[k+'_reason']))
            need(0<=s<=maximum and refs and refs<=ids.keys(),g+' 评分 '+k)
            used|=refs
        need(used==set(x['key_sources'].split()),g+' 理由来源')
        val=sum(scores)
        label='暂时淘汰' if val<65 else ('需要补充证据' if val<80 else '优先进入商业验证')
        need(int(x['total'])==val and x['decision']==label,g+' 合计或门槛')
        less=0
        if n['T']:less=min(max(0,scores[1]-12),3 if n['P']+n['W'] else 25)
        for name,value in [('base',val),('no_tenders',val-less),('free_substitute_pressure',val-(1 if scores[3]<9 else 3)),('recent_only_penalty',val-(5 if recent<3 else 3 if recent<5 else 0))]:
            need(int(test[g][name])==value,g+' 反事实结果 '+name)
            series[name][g]=(-value,-scores[1],-scores[0],g)
    need(Counter(union)==Counter(rows.keys()),'未覆盖或重复分组')
    for k,values in series.items():
        for i,g in enumerate(sorted(values,key=values.get),1):
            need(int(test[g]['rank_'+k])==i and (k!='base' or int(catalog[g]['rank'])==i),g+' 名次 '+k)
    ranked=sorted(catalog,key=series['base'].get)
    need(ranked[:3]==['SKU','CERT','STORE'] and all(int(catalog[g]['total'])<80 for g in ranked) and sum(int(x['total'])>=65 for x in catalog.values())==10,'候选门槛')
    need(len(list((O/'detailed_reports').glob('*.md')))==10,'专题数量')
    for g in ranked[:10]:
        p=O/catalog[g]['report'];body=p.read_text(encoding='utf8')
        need(re.findall(r'^## ([A-H])\s',body,re.M)==list('ABCDEFGH'),g+' A 至 H 章节')
        need(catalog[g]['total']+'/100' in body and all(f'[{k}](' in body for k in catalog[g]['demand_ids'].split()),g+' 题名与来源')
    fit=unique(records(R/'pilot_evidence_fit.csv'),'demand_id')
    need(len(fit)==52 and set(fit)=={k for k,r in rows.items() if r['cluster_id'] in ranked[:3]},'复核覆盖')
    for k,x in fit.items():
        need(x['opportunity_id']==rows[k]['cluster_id'] and x['url']==ids[k]['url'] and x['payment_code']==rows[k]['payment_code'] and x['fit_code']in ('K','O','S') and x['justification'],k+' 交付贴合度')
    for g,K,T in zip(ranked,[5,10,1],[3,4,0]):
        core=[x for x in fit.values() if x['opportunity_id']==g and x['fit_code']=='K']
        need(len(core)==K and sum(t['payment_code']=='T'for t in core)==T and not any(t['payment_code'] in ('P','W') for t in core),g+' 贴合付费')
    print('评分通过。24 个方向、144 项理由、4 套排序、10 份专题和 52 条任务复核。')
    return ranked

def financial(order,ids):
    # 用有理数独立复算，不调用随附 Decimal 计算器。
    from fractions import Fraction as F
    raw=records(S/'scenario_inputs.csv')
    out=records(S/'financial_scenarios.csv')
    need(len(raw)==len(out)==30,'情景条数')
    expected=[(i,j)for i in order[:10] for j in ['保守','基准','乐观']]
    stated={}
    for (g,case),a,b in zip(expected,raw,out):
        need((g,case)==(a['opportunity_id'],a['scenario'])==(b['opportunity_id'],b['scenario']) and a['product']==b['product'],'产品和情景不能错位')
        need(set(a['fee_source_ids'].split())<=ids.keys(),g+' 费率来源')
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
        need(0<q<=n('prospects') and 0<=loss<1 and variable_time>0,g+' 输入')
        def numreq(cost,m):return math.ceil(cost/m) if m>0 else '无解'
        fea='可达' if c>0 and c*capacity>=full else '不可达'
        calc=[P,nr,fixedfee+n('payment_rate')*P,n('platform_rate')*P,n('api_gbp'),n('variable_infra_gbp'),d*w/60,h*w/60,cash/q,w*t/60/q,acquire,gross,100*gross/nr,ltv,ltv-acquire,c0,c,n('monthly_hosting_gbp'),op-monthly,monthly,op,dev,full-op,full,numreq(monthly,c0),numreq(op,c),numreq(full,c),variable_time,capacity,fea,math.floor((w*t/60+cash)/gross)+1 if gross>0 else '无解',P-c/(1-loss),c-w/2,c-acquire,c-P*(1-loss)/5,c0-variable_time*30]
        need(len(calc)==len(b)-3,'财务字段数')
        for name,z in zip(list(b)[3:],calc):
            if isinstance(z,(int,str)):
                need(str(z)==b[name],g+case+name)
            else:
                need(abs(z-F(b[name]))<=F(1,20000),g+case+name)
        if case=='基准':
            stated[g]=b
    channels=records(V/'channel_limits.csv')
    need(len(channels)==3,'成本边界')
    for row,g,cac,profit in zip(channels,order,(25,40,20),(10,20,4)):
        a=next(x for x in raw if x['opportunity_id']==g and x['scenario']=='基准')
        gp=F(stated[g]['gross_profit_gbp'])
        e=min(F(cac),gp-profit)
        allowed=(e*n('new_payers')-n('acquisition_cash_gbp'))*60/n('owner_gbp_per_hour')
        paid=n('new_payers')
        alt=n('prospects')*n('owner_gbp_per_hour')/4+n('acquisition_cash_gbp')
        need(row['opportunity_id']==g and F(row['ceiling_acquisition_minutes'])==allowed and F(row['ceiling_minutes_per_qualified_quote'])==allowed/n('prospects'),g+' 获客分钟')
        need(abs(F(row['contribution_at_15min_per_quote_gbp'])-gp+alt/paid)<F(1,5000) and int(row['minimum_payers_at_15min'])==math.ceil(alt/e),g+' 慢速渠道')
    print('金额通过。30 组 × 36 项财务输出独立复算，另验三组获客上限。')
    return stated

def workbook(base):
    with zipfile.ZipFile(S/'decision_model.xlsx') as z:
        need(z.testzip() is None,'Excel 压缩结构')
        sheets=ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')
        need([t.attrib['name'] for t in sheets]==['决策','参数','测算'],'Excel 工作表')
        strs=[''.join(x.itertext())for x in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('{*}si')]
        tabs=[];count=0
        for i in (1,2,3):
            xml=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i))
            values={}
            for cell in xml.findall('.//{*}c'):
                addr=cell.attrib['r'];v=cell.find('{*}v');q=cell.find('{*}f')
                need(cell.get('t')!='e','Excel 错误 '+addr)
                if q is not None:
                    count+=1
                    need(v is not None and v.text is not None and '#REF!' not in (q.text or ''),'Excel 未计算 '+addr)
                if v is not None:values[addr]=strs[int(v.text)]if cell.get('t')=='s' else v.text
            if i==1:need(xml.find('.//{*}dataValidation') is not None,'Excel 情景选择')
            if i>1:need(xml.find('.//{*}pane')is not None,'Excel 表头')
            tabs.append(values)
        front,control,result=tabs
        need(float(front['D4'])==2 and all(t['E4']=='基准'for t in tabs),'Excel 默认情景')
        for i,(g,b) in enumerate(base.items()):
            col=chr(68+i)
            need(control[col+'6']==g==result[col+'6'],g+' Excel 列')
            for j,metric in enumerate(('price_gbp','cac_gbp','gross_margin_pct','ltv_12m_gbp','first_order_contribution_gbp','monthly_full_fixed_gbp','be_full_payers','capacity_payers_month','owner_hours_per_first_order','full_be_feasible')):
                val=front[chr(68+j)+str(i+7)]
                if b[metric] in ('无解','可达','不可达'):
                    need(val==b[metric],g+' 工作簿状态')
                else:
                    scale=100 if metric=='gross_margin_pct' else 1
                    need(abs(float(val)*scale-float(b[metric]))<.000051,g+' Excel '+metric)
        need([[int(float(front[c+str(r)])) for c in 'DEF']for r in (21,22,23)]==[[2,2,12],[17,18,63],[170,179,572]],'收入目标人数')
        need(abs(float(front['J20'])-889.906667)<.0001,'产能月余额')
        print('工作簿结构和缓存通过。已核对三张表、100 个基准结果与目标人数。')

def links(ids):
    allowed={k:t['url'].replace('(','%28').replace(')','%29')for k,t in ids.items()}
    urls=set(allowed.values())
    counts=Counter(); refs=set()
    for p in ROOT.rglob('*.md'):
        body=p.read_text(encoding='utf8')
        need(not re.search(r'\{[a-z_]+\d*\.\d+[^}]*\}|turn\d+search\d+|[/]Users[/]|\ue200cite',body),'正文存在未解析的引用或私有路径 '+p.name)
        for title,u in re.findall(r'\[([^\[\]\n]+)\]\(([^)\n]+)\)',body):
            if u.startswith(('http://','https://')):
                need(u in urls,p.name+' 未入库网址 '+u)
                counts['external']+=1
                if re.match(r'^[DE]\d{3}',title):
                    k=title[:4];need(allowed.get(k)==u,p.name+' 错引 '+k)
                    if p.name=='evidence_index.md':refs.add(k)
            else:
                loc=(p.parent/u.split('#')[0]).resolve()
                need(ROOT in loc.parents and loc.exists(),p.name+' 无效文件 '+u)
                counts['local']+=1
    need(refs==set(allowed),'证据索引缺页 '+str(sorted(set(allowed)-refs)))
    print('链接一致。已核对 %d 个外部引用及 %d 个本地链接，未重新请求网站。'%(counts['external'],counts['local']))

def integrity():
    files=(ROOT/'MANIFEST.sha256').read_text(encoding='utf8').splitlines()
    for row in files:
        digest,file=row.split('  ',1)
        t=(ROOT/file).resolve()
        need(ROOT in t.parents and t.is_file() and hashlib.sha256(t.read_bytes()).hexdigest()==digest,'文件有变更或缺失 '+file)
    print('原始文件校验通过，共 %d 份。'%len(files))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--integrity',action='store_true')
    opt=parser.parse_args()
    ids,rows,strict=evidence()
    ranked=opportunity(ids,rows,strict)
    workbook(financial(ranked,ids))
    links(ids)
    if opt.integrity:integrity()
