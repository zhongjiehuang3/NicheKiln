"""离线首轮试验复盘。只在本地读取去身份化的 CSV，无网络。"""
from pathlib import Path
import csv, statistics, argparse, decimal, collections
from decimal import Decimal as D
root=Path(__file__).resolve().parents[1]/'validation'
gates={'SKU':(14,20,3,59,60,45,25,10,1),'CERT':(10,15,2,119,55,95,40,20,1),'STORE':(12,20,3,399,455,50,20,4,D("9.10"))}
cols=['project','case_id','channel','quote_day','quote_local','activation_day','settled_day','received_local','refunded_local','fee_local','direct_cost_local','delivery_min','support_min','accepted_day','second_day','second_kind','action_verified','incident','open_risk','reason']
costcols=['project','day','category','channel','minutes','cash_local']
allowed={'partner','market','optin','event','other'}
def parse(path,keys):
 with open(path,encoding='utf-8-sig',newline='') as fp:
  n=csv.DictReader(fp)
  if n.fieldnames!=keys:raise ValueError('表头不一致 '+str(path))
  rows=list(n)
  if any(None in r or any(v is None for v in r.values()) for r in rows):raise ValueError('CSV 列数错误')
  return rows
def money(x):
 if x is None or not str(x).strip():raise ValueError('缺少数字。仅在确认没有该项成本或收款时才录入0')
 x=D(x)
 if not x.is_finite() or x<0:raise ValueError('必须填非负有限数字')
 return x
def fmt(x):
 return str(x.quantize(D('.01'),rounding=decimal.ROUND_HALF_UP))
def analyze(g,rows,costs):
 days,N,goal,price,cap,mins,cac_cap,minu,fx=gates[g]
 r=[x for x in rows if x['project']==g];c=[x for x in costs if x['project']==g]
 def tick(v):
  j=int(v or '0')
  if j<0 or j>days:raise ValueError('事件日期超出本轮范围')
  return j
 if not r and not c:return dict(project=g,quotes=0,decision='未启动，不能计算转化或 CAC')
 ids=set()
 fees=var=effort=revenue=ref=acq=total_t=total_cash=other=D(0)
 n=paid=repeat=fresh=action=active=incident=pending=second_ready=0
 if len(r)>N:raise ValueError('报价数超出预注册分母。按实际先后锁定首轮，不得挑选成功案例')
 t=[]; channels=collections.defaultdict(lambda:[0,0,0]); cost_by=collections.defaultdict(D); net_by=collections.defaultdict(D)
 for z in c:
  if not tick(z['day']) or z['category'] not in ('acq','setup','other'):raise ValueError('活动日或费用类别错误')
  m,exp=money(z['minutes']),money(z['cash_local'])
  total_t+=m;total_cash+=exp
  if z['category']=='acq':
   if z['channel'] not in allowed:raise ValueError('获客记录须归到具体渠道。共同投入按实际用时分配，不重复计算')
   acq+=exp/fx+m/3;cost_by[z['channel']]+=exp/fx+m/3
  else:
   if z['channel']:raise ValueError('准备及其他支出不填渠道')
   other+=exp/fx+m/3
 for z in r:
  key=z['case_id'].strip().casefold()
  if not key or key in ids:raise ValueError('同项目重复或空编号')
  ids.add(key)
  if z['channel'] not in allowed:raise ValueError('渠道须使用指定代号')
  q,a,s,ok,d=[tick(z[k]) for k in ('quote_day','activation_day','settled_day','accepted_day','second_day')]
  if not q or money(z['quote_local'])!=price or (a and a<q) or (ok and (not a or ok<a)) or (s and s<q) or (d and (not a or d<=a)):raise ValueError('核对报价、激活、验收及日期顺序')
  if z['second_kind'] not in ('none','new','replay','change') or bool(d)!=(z['second_kind']!='none'):raise ValueError('复用类型与日期不符')
  if (g=='CERT' and z['second_kind'] not in ('none','change')) or (g!='CERT' and z['second_kind']=='change'):raise ValueError('复用口径错误')
  if any(z[k] not in ('0','1') for k in ('action_verified','incident','open_risk')):raise ValueError('标记只允许 0 或 1')
  rec,refund,fee,vc,work,sup=[money(z[k]) for k in ('received_local','refunded_local','fee_local','direct_cost_local','delivery_min','support_min')]
  if rec not in (0,price) or (rec>0)!=bool(s) or refund>rec:raise ValueError('仅支持本轮固定全价，须已入账并关联日，退款不得超过已收')
  if (not rec or not a) and z['action_verified']=='1':raise ValueError('未收款或未激活客户不记付费行动')
  active+=bool(a);paid+=rec>0
  net=(rec==price and not refund and ok>0 and z['open_risk']=='0')
  by=channels[z['channel']];by[0]+=1;by[1]+=int(rec>0);by[2]+=int(net)
  net_by[z['channel']]+=(D(int(net))*price-fee-vc)/fx-(work+sup)/3
  n+=net;incident+=int(z['incident']);pending+=int(z['open_risk']=='1' or (rec>refund and not ok))
  if net:
   t.append(work+sup);action+=int(z['action_verified'])
   second_ready+=days-a>=(7 if g=='CERT' else 1)
   if d and d-a>=(7 if g=='CERT' else 1):
    repeat+=1;fresh+=z['second_kind']=='new'
  fees+=fee;var+=vc;revenue+=rec;ref+=refund;total_t+=work+sup;total_cash+=vc+fee;effort+=(work+sup)/3
 total=(D(n)*price-fees-var)/fx-effort-acq
 med=statistics.median(t) if t else None
 spent=(total_t>720 or total_cash>D(cap))
 decision='尚未达标，保留观察或停止，不开发'
 if incident or spent:decision='触发质量或上限红线，暂停'
 elif not cost_by or set(channels)-set(cost_by):decision='未填全获客记录，结论无效'
 elif pending:decision='未决或退改期未结束，暂定'
 elif len(r)<N:decision='报价分母不足，不能确认'
 elif n<=(0 if g=='CERT' else 1) or total<=0:decision='停止本轮报价'
 elif n>=goal and repeat>=2 and (g=='CERT' or fresh>=1) and (g!='SKU' or action>=2) and med<=mins and acq/n<=cac_cap and total/n>=minu:decision='数字门槛通过，仍需人工检查渠道、授权、错误与数据删除'
 if (total_t>=720 or total_cash>=D(cap)) and not spent and not incident:decision+='。已到预算或时间上限，不再投入'
 breakdown={}
 for ch in sorted(set(channels)|set(cost_by)):
  qv,sv,nv=channels[ch]
  breakdown[ch]=dict(quotes=qv,settled=sv,net=nv,acq_gbp=fmt(cost_by[ch]) if ch in cost_by else None,
    net_cac_gbp=fmt(cost_by[ch]/nv) if nv and ch in cost_by else None,
    total_contribution_gbp=fmt(net_by[ch]-cost_by[ch]) if ch in cost_by else None)
 covered=bool(cost_by) and not set(channels)-set(cost_by)
 return dict(project=g,quotes=len(r),activations=active,first_settlements=paid,accepted_unreversed=n,net_paid_pct=fmt(D(n)*100/len(r)) if r else None,eligible_window=second_ready,second_use=repeat,new_batch=fresh,action_count=action,
  by_channel=breakdown,longest_service_min=fmt(max(t)) if t else None,
  received_after_refunds_local=fmt(revenue-ref),spent_local=fmt(total_cash),total_hours=fmt(total_t/60),total_cac_outlay_gbp=fmt(acq) if covered else None,cac_per_first_gbp=fmt(acq/paid) if paid and covered else None,cac_per_net_gbp=fmt(acq/n) if n and covered else None,
  median_service_min=fmt(D(med)) if med!=None else None,cohort_contribution_gbp=fmt(total) if covered else None,per_net_gbp=fmt(total/n) if n and covered else None,
  after_oneoff_and_other_gbp=fmt(total-other) if covered else None,unresolved=pending,incidents=incident,decision=decision)
def evaluate(folder):
 rows=parse(folder/'cohort_log.csv',cols);costs=parse(folder/'expense_log.csv',costcols)
 if any(z['project'] not in gates for z in rows+costs):raise ValueError('未知试验代号')
 return [analyze(g,rows,costs)for g in gates]
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--folder',type=Path,default=root)
 for x in evaluate(parser.parse_args().folder):print('  '.join(str(k)+'='+str(v) for k,v in x.items()))
