"""Recalculate unit economics using the standard library. The default compares values without writing. Pass --input and a new --output path to test assumptions."""
import argparse, csv, math, sys
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING, ROUND_FLOOR
root=Path(__file__).resolve().parents[1]
def read(path):
 with Path(path).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def number(x):
 return format(x.quantize(D('.0001'),rounding=ROUND_HALF_UP),'f') if isinstance(x,D) else str(x)
def compute(row):
 def n(key):return D(row[key])
 keys=list(row)[4:27]
 if any(not n(k).is_finite() or n(k)<0 for k in keys):raise ValueError('All inputs must be limited and not negative')
 if any(n(k)<=0 for k in ('local_price','local_per_gbp','payback_months','hours_cap_per_month')):raise ValueError('Test price, exchange rate, amortized months and gross hours of work shall be positive')
 if any(n(k)!=int(n(k)) for k in ('prospects','new_payers')):raise ValueError('Numbers must be integer')
 if n('hours_cap_per_month')<n('monthly_upkeep_hours'):raise ValueError('Fixed maintenance exceeded total working hours')
 if sum(n(k) for k in ('payment_rate','refund_rate','platform_rate'))>=1:raise ValueError('The sum of the rates and refunds should be less than1, otherwise the cost cannot be covered')
 P=n('local_price')/n('local_per_gbp')
 B=n('new_payers'); H=n('owner_gbp_per_hour')
 if B<=0 or B>n('prospects'):raise ValueError('The scenario requires an active payment of no more than a valid touch. Stop when the real deal is zero, not replace CAC with zero.')
 if any(n(k)<0 or n(k)>1 for k in ('payment_rate','refund_rate','platform_rate')):raise ValueError('The percentage input should read0Present1')
 cash_acq=n('acquisition_cash_gbp')/B
 acqh=n('acquisition_minutes')/60/B
 cac=cash_acq+acqh*H
 dh=n('delivery_minutes')/60;sh=n('support_minutes')/60
 fee=P*n('payment_rate')+n('payment_fixed_gbp')
 platform=P*n('platform_rate');net=P*(1-n('refund_rate'))
 varcash=fee+platform+n('api_gbp')+n('variable_infra_gbp')
 gp=net-varcash-(dh+sh)*H; contribution=gp-cac
 cashcon=net-varcash-cash_acq
 repeat=n('expected_repeat_orders_12m')
 ltv=gp*(1+repeat)
 f_cash=n('monthly_hosting_gbp')+n('other_fixed_gbp')
 f_maint=n('monthly_upkeep_hours')*H
 f=f_cash+f_maint
 build=n('build_cash_gbp')+n('build_hours')*H
 amort=build/n('payback_months')
 full=f+amort
 duration=acqh+dh+sh
 def ceil(x):return int(x.to_integral_value(rounding=ROUND_CEILING))
 def be(cost,marge):return ceil(cost/marge) if marge>0 else 'No solution'
 avail=n('hours_cap_per_month')-n('monthly_upkeep_hours')
 capacity=int((avail/duration).to_integral_value(rounding=ROUND_FLOOR)) if duration>0 else 'Unset'
 fullbe=be(full,contribution)
 reach='Feasible' if isinstance(fullbe,int) and isinstance(capacity,int) and fullbe<=capacity else 'Infeasible'
 # Hold acquisition spend fixed and solve for the minimum profitable number of buyers.
 minwins=int(((cac*B)/gp).to_integral_value(rounding=ROUND_FLOOR))+1 if gp>0 else 'No solution'
 minprice=(cac+(dh+sh)*H+n('api_gbp')+n('variable_infra_gbp')+n('payment_fixed_gbp'))/(1-n('payment_rate')-n('refund_rate')-n('platform_rate'))
 result=dict(opportunity_id=row['opportunity_id'],product=row['product'],scenario=row['scenario'],price_gbp=P,
  net_sales_gbp=net,payment_fee_gbp=fee,platform_fee_gbp=platform,api_gbp=n('api_gbp'),variable_infra_gbp=n('variable_infra_gbp'),
  delivery_gbp=dh*H,support_gbp=sh*H,cash_cac_gbp=cash_acq,acquisition_labour_gbp=acqh*H,cac_gbp=cac,
  gross_profit_gbp=gp,gross_margin_pct=gp/net*100,ltv_12m_gbp=ltv,ltv_less_cac_gbp=ltv-cac,
  cash_contribution_gbp=cashcon,first_order_contribution_gbp=contribution,
  monthly_hosting_gbp=n('monthly_hosting_gbp'),monthly_maintenance_gbp=f_maint,monthly_cash_fixed_gbp=f_cash,monthly_fixed_gbp=f,
  build_total_gbp=build,monthly_build_amortisation_gbp=amort,monthly_full_fixed_gbp=full,
  be_cash_payers=be(f_cash,cashcon),be_operating_payers=be(f,contribution),be_full_payers=fullbe,owner_hours_per_first_order=duration,
  capacity_payers_month=capacity,full_be_feasible=reach,minimum_wins_for_positive_contribution=minwins,unit_floor_price_gbp=minprice,
  first_order_if_extra_30min_gbp=contribution-H/2,first_order_double_cac_gbp=gp-2*cac,
  first_order_if_price_minus_20pct_gbp=contribution-P*D('.20')*(1-n('refund_rate')-n('payment_rate')-n('platform_rate')),
  first_order_if_hourly_30gbp=contribution-duration*(D(30)-H))
 return {k:number(v) for k,v in result.items()}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--input',type=Path,default=root/'strategy/scenario_inputs.csv')
 p.add_argument('--output',type=Path,help='Write a new CSV. Without this option, verify the published results.')
 args=p.parse_args()
 source=read(args.input)
 if not source:sys.exit("There's no measurable record")
 if list(source[0])!=list(read(root/'strategy/scenario_inputs.csv')[0]):sys.exit('Please maintain the original header and order')
 if len({(r['opportunity_id'],r['scenario']) for r in source})!=len(source):sys.exit('Duplicate project and scenario pair')
 rows=[compute(x) for x in source]
 if args.output:
  with args.output.open('x',encoding='utf-8-sig',newline='') as f:
   wr=csv.DictWriter(f,list(rows[0]),lineterminator='\n');wr.writeheader();wr.writerows(rows)
  print('Generated',len(rows),'Groups')
 else:
  if rows!=read(root/'strategy/financial_scenarios.csv'):sys.exit('The results are not the same as the attached version. If new parameters are used, specify --output New path.')
  print('Pass.',len(rows),'scenarios match the published calculations.')
if __name__=='__main__':main()
