import fs from "node:fs/promises";
import {Workbook,SpreadsheetFile} from "@oai/artifact-tool";
const [input,result] = JSON.parse(await fs.readFile("work/finance-in.json","utf8"));
const cases=['保守','基准','乐观'], data=cases.map(x=>input.filter(y=>y.scenario===x)), main=data[1];
const cols="DEFGHIJKLM".split(""), files='outputs/ai-business-lab/strategy/';
const wb=Workbook.create(), [front,ass,calc]=['决策','参数','测算'].map(x=>wb.worksheets.add(x));
front.tabColor="#163556";ass.tabColor="#5281A4";
const f=(s,a)=>s.getRange(a), value=(s,a,v)=>{f(s,a).values=[[v]]}, formula=(s,a,v)=>{f(s,a).formulas=[['='+v]]};
const ink='#183452',muted='#466079',line='#9BB3C8',tint='#E6F0F7',sub='#F2F6FA',green='#127451',blue='#144DB6',teal='#0C665E',dark='#000000';
const money='"£"#,##0.00;("£"#,##0.00);"-"', dec='#,##0.00;(#,##0.00);"-"', num='#,##0;(#,##0);"-"', pct='0.0%;(0.0%);"-"';
const precise='"£"#,##0.000;("£"#,##0.000);"-"';
const fix={fill:'#FCE5E1',font:{color:'#90251B',bold:true}};
const tag=(s,r,t)=>{value(s,'C'+r,t);let a=f(s,'C'+r+':M'+r);a.format.fill=tint;a.format.font.bold=true;a.format.font.color=ink;a.format.borders={top:{style:'thin',color:line}}};
function note(s,a,t){value(s,a,t);const b=f(s,a);b.format.font.color=muted;b.format.font.italic=true;b.format.horizontalAlignment='left'}
function heading(s,r,cells){
 const a=f(s,'C'+r+':M'+r);a.values=[cells];a.format.fill=ink;a.format.font.color='#FFFFFF';a.format.font.bold=true;a.format.horizontalAlignment='center';a.format.rowHeight=24;a.format.borders={insideVertical:{style:'thin',color:'#FFFFFF'}};
}
function target(s,a,fmt,rules){
 const b=f(s,a);b.format.fill='#FFF3C9';b.format.font.color=blue;b.format.horizontalAlignment='right';b.setNumberFormat(fmt);
 if(rules)s.dataValidations.add({range:a,rule:rules});
}
function setCase(s) {
 value(s,'C4','当前情景');
 f(s,'C4').format.font.bold=true;
 if(s===front){value(s,'D4',2); target(s,'D4','0',{type:'whole',operator:'between',formula1:1,formula2:3});
 formula(s,'E4','IF(OR(D4=1,D4=2,D4=3),CHOOSE(D4,"保守","基准","乐观"),"待填")')}
 else {formula(s,'D4',"'决策'!$D$4");formula(s,'E4',"'决策'!$E$4");f(s,'D4').format.font.color=green}
 let a=f(s,'D4:E4');a.format.borders={preset:'outside',style:'dashed',color:line};a.format.horizontalAlignment='center';a.format.font.bold=true;f(s,'E4').format.font.color=green;
}
function setup(s,title,end){
 s.showGridLines=false;const block=f(s,'C1:M'+end);
 block.format.font={name:'Arial',size:11,color:ink};block.format.verticalAlignment='center';block.format.rowHeight=19;block.format.wrapText=false;
 f(s,'A1:B1').format.columnWidthPx=11;f(s,'C1').format.columnWidthPx=s===front?222:207;f(s,'D1:M1').format.columnWidthPx=s===front?105:99;
 f(s,'A1').format.rowHeight=9;
 value(s,'C2',title);let a=f(s,'C2:M2');a.format.rowHeight=30;a.format.font.size=16;a.format.font.bold=true;a.format.borders={bottom:{style:'thin',color:ink}};
 f(s,'C4:M4').format.rowHeight=24; setCase(s);
 if(s!==front){s.freezePanes.freezeRows(6);s.freezePanes.freezeColumns(3);heading(s,6,['每列一个项目',...main.map(x=>x.opportunity_id)])}
}
setup(front,'十个机会的首单贡献与月度产能',30);
setup(ass,'直收试价与三组经营假设',66);
setup(calc,'每单成本、每月打平人数与工时',48);
note(front,'C3','2026 年 12 月 12 日    按英镑折算。仅模拟每位新客的第一单，尚无真实成交。');
note(front,'F4','在 D4 输入 1 保守、2 基准或 3 乐观。浅黄色蓝字可改。各项目顺序与研究排名一致。');
note(ass,'C3','研究假设取自同目录 scenario_inputs.csv。费用与汇率依据见下方。改数后查看「决策」，各组独立切换。');
note(calc,'C3','以英镑计价。绿色数字来自参数表，黑色为本表计算。费用为正数，扣减时已减去。');
note(calc,'F4','贡献已扣获客与变动人工。打平计算不依赖复购，月度产能不代表可获客数。');
const pos={type:'decimal',operator:'greaterThan',formula1:0},nonneg={type:'decimal',operator:'greaterThanOrEqual',formula1:0},whole={type:'whole',operator:'greaterThanOrEqual',formula1:0},ratio={type:'decimal',operator:'between',formula1:0,formula2:1};
for(const [p,q,t,key,fmt] of [['F','G','时薪 £','owner_gbp_per_hour',dec],['H','I','月工时','hours_cap_per_month',num],['J','K','摊销月数','payback_months',num],['L','M','人民币 / £','local_per_gbp',dec]]){
 value(ass,p+'4',t);f(ass,p+'4').format.horizontalAlignment='center';value(ass,q+'4',Number(main[p==='L'?2:0][key]));target(ass,q+'4',fmt,p==='F'?nonneg:pos)
}
const fixed=[
 ['本币票价','local_price',dec,pos],['每批合格报价数','prospects',num,whole],['固定支付费 £ / 单','payment_fixed_gbp',dec,nonneg],['平台抽成','platform_rate',pct,ratio],
 ['模型 API £ / 单','api_gbp',dec,nonneg],['托管 £ / 月','monthly_hosting_gbp',dec,nonneg],['维护时数 / 月','monthly_upkeep_hours',dec,nonneg],['其他固定 £ / 月','other_fixed_gbp',dec,nonneg],
 ['开发时数','build_hours',dec,nonneg],['开发现金 £','build_cash_gbp',dec,nonneg]];
const varying=[
 ['每批首付新客数','new_payers',num,whole],['整批获客分钟','acquisition_minutes',num,nonneg],['整批获客现金 £','acquisition_cash_gbp',dec,nonneg],
 ['交付分钟 / 单','delivery_minutes',num,nonneg],['支持分钟 / 单','support_minutes',num,nonneg],['退款预留比例','refund_rate',pct,ratio],
 ['支付费率','payment_rate',pct,ratio],['变动设施 £ / 单','variable_infra_gbp',dec,nonneg],['年内复购单数 / 人','expected_repeat_orders_12m',dec,nonneg]];
const R=(r,n=0)=>'D'+r+':M'+(r+n), wide=(r,n=0)=>'C'+r+':M'+(r+n);
f(ass,wide(7)).values=[['试价币种',...main.map(x=>x.currency)]];f(ass,R(7)).format.horizontalAlignment='right';
for (const [idx,[label,key,fmt,rules]] of fixed.entries()){
 const r=idx+8;f(ass,wide(r)).values=[[label,...main.map(x=>+x[key])]];target(ass,R(r),fmt,rules);
 if(fmt===pct)f(ass,wide(r)).format.font.italic=true;
}
for(const [idx,[label,key,fmt,rules]] of varying.entries()){
 const r=18+idx*4;tag(ass,r,label);
 f(ass,R(r)).formulas=[cols.map(c=>{
 const loc=[1,2,3].map(d=>c+(r+d));
 return '=IF($E$4="待填","待填",IF(CHOOSE($D$4,'+loc.map(x=>'ISNUMBER('+x+')').join(',')+'),CHOOSE($D$4,'+loc.join(',')+'),"待填"))';
 })]; f(ass,R(r)).setNumberFormat(fmt);f(ass,R(r)).format.font.color=dark;
 f(ass,wide(r+1,2)).values=data.map((rows,j)=>[cases[j],...rows.map(x=>+x[key])]);
 f(ass,'C'+(r+1)+':C'+(r+3)).setNumberFormat('  @');target(ass,R(r+1,2),fmt,rules);
 if(fmt===pct)f(ass,wide(r,3)).format.font.italic=true;
}
const activeRows=varying.map((_,i)=>18+i*4);
value(ass,'C54','本列可否计算');
f(ass,R(54)).formulas=[cols.map(c=>{
 let act=activeRows.map(r=>c+r).join(','), all=c+'8:'+c+'17,'+act;
 return '=IF(OR(COUNT('+all+')<>19,COUNT($G$4,$I$4,$K$4)<>3,AND('+c+'7="CNY",NOT(ISNUMBER($M$4)))),"待填",IF(OR(MIN('+all+')<0,'+c+'8=0,'+c+'9<1,'+c+'18>'+c+'9,'+c+'9<>INT('+c+'9),'+c+'18<>INT('+c+'18),'+c+'11+'+c+'38+'+c+'42>=1,$I$4<'+c+'14,$G$4<0,$K$4<=0,AND('+c+'7="CNY",$M$4<=0)),"需调整",IF('+c+'18=0,"无成交","可算")))'
})]; f(ass,wide(54)).format.font.bold=true;f(ass,R(54)).format.horizontalAlignment='right';f(ass,R(54)).conditionalFormats.addCustom('D54<>"可算"',fix);
tag(ass,56,'参数依据与使用范围');
for(const [i,str] of [
 '浅黄蓝字可改，深色行是已选情景值。付款人数不能超过报价数。零成交时不推算单客成本，缺值请补填。',
 'STORE 按人民币报价，其余按英镑。先补足本批总投入，再看实际退费。其他现金成本、税和保险应按实际情况另计。',
 'E050   英国标准卡费率基准 1.5% 加 £0.20。保守费率是研究假设。    https://stripe.com/gb/pricing',
 'E052   微信支付各类目费率有别。模型假设 0.6% 至 1%。    https://pay.wechatpay.cn/static/applyment_guide/applyment_detail_website.shtml',
 'E059   英国领事部门 2026 年 12 月表，仅用于情景换算。以上来源均于 2026 年 12 月 12 日查阅。',
 'https://www.gov.uk/csv-preview/6b0d9b54c29db7468056c298/consular-exchange-rates-December-2026.csv',
 '其余为试算值。使用平台收款时按实际规则替换费率及最低费用，避免重复计费。定价依据见各专题及 business_model.md。'
].entries())note(ass,'C'+(57+i),str);
const specs=[
 [7,'参数状态',"'参数'!@54",null],
 [8,'票面价格',"'参数'!@8/IF('参数'!@7=\"CNY\",'参数'!$M$4,1)",money,'price_gbp'],
 [9,'扣预计退款后收入',"@8*(1-'参数'!@38)",money,'net_sales_gbp'],
 [10,'支付手续费',"@8*'参数'!@42+'参数'!@10",dec,'payment_fee_gbp'],
 [11,'平台抽成金额',"@8*'参数'!@11",dec,'platform_fee_gbp'],
 [12,'模型 API 与交付耗材',"'参数'!@12+'参数'!@46",dec],
 [13,'交付人工',"'参数'!@30/60*'参数'!$G$4",dec,'delivery_gbp'],
 [14,'支持人工',"'参数'!@34/60*'参数'!$G$4",dec,'support_gbp'],
 [15,'单笔毛利','@9-SUM(@10:@14)',money,'gross_profit_gbp'],
 [16,'毛利率','@15/@9',pct,'gross_margin_pct'],
 [17,'12 个月毛利 LTV',"@15*(1+'参数'!@50)",money,'ltv_12m_gbp'],
 [19,'整批获客现金',"'参数'!@26",money],
 [20,'整批获客劳动',"'参数'!@22/60*'参数'!$G$4",dec],
 [21,'首付新客数',"'参数'!@18",num],
 [22,'单客现金成本','@19/@21',dec,'cash_cac_gbp'],
 [23,'单客获客劳动','@20/@21',dec,'acquisition_labour_gbp'],
 [24,'获客成本 CAC','SUM(@22:@23)',money,'cac_gbp'],
 [25,'12 个月毛利减 CAC','@17-@24',money,'ltv_less_cac_gbp'],
 [26,'首单现金贡献','@9-SUM(@10:@12)-@22',money,'cash_contribution_gbp'],
 [27,'首单贡献','@15-@24',money,'first_order_contribution_gbp'],
 [29,'每月固定现金',"'参数'!@13+'参数'!@15",money,'monthly_cash_fixed_gbp'],
 [30,'每月维护人工',"'参数'!@14*'参数'!$G$4",dec,'monthly_maintenance_gbp'],
 [31,'每月经营固定成本','SUM(@29:@30)',money,'monthly_fixed_gbp'],
 [32,'开发总成本',"'参数'!@16*'参数'!$G$4+'参数'!@17",money,'build_total_gbp'],
 [33,'每月开发摊销',"@32/'参数'!$K$4",dec,'monthly_build_amortisation_gbp'],
 [34,'含摊销月固定成本','@31+@33',money,'monthly_full_fixed_gbp'],
 [35,'仅现金打平人数','IF(@26>0,ROUNDUP(@29/@26,0),"无解")',num,'be_cash_payers'],
 [36,'经营打平人数','IF(@27>0,ROUNDUP(@31/@27,0),"无解")',num,'be_operating_payers'],
 [37,'全成本打平人数','IF(@27>0,ROUNDUP(@34/@27,0),"无解")',num,'be_full_payers'],
 [38,'每位新客总工时',"('参数'!@22/@21+'参数'!@30+'参数'!@34)/60",dec,'owner_hours_per_first_order'],
 [39,'每月最多新客数',"IF(@38>0,INT(('参数'!$I$4-'参数'!@14)/@38),\"未设\")",num,'capacity_payers_month'],
 [40,'能否在产能内打平','IF(AND(ISNUMBER(@37),ISNUMBER(@39),@37<=@39),"可达","不可达")',null,'full_be_feasible'],
 [41,'满负荷时月余额','IF(ISNUMBER(@39),@39*@27-@34,"未设")',money],
 [43,'多用半小时后贡献',"@27-'参数'!$G$4/2",money,'first_order_if_extra_30min_gbp'],
 [44,'获客成本翻倍后贡献','@15-2*@24',money,'first_order_double_cac_gbp'],
 [45,'降价两成后贡献',"@27-20%*(@9-@11-@8*'参数'!@42)",money,'first_order_if_price_minus_20pct_gbp'],
 [46,'时薪 £30 时贡献',"@27-@38*(30-'参数'!$G$4)",money,'first_order_if_hourly_30gbp']
];
tag(calc,18,'获客与首单贡献');tag(calc,28,'每月成本与打平人数');tag(calc,42,'单独改变一个条件');
for (const [r,label,expression,fmt] of specs) {
 const total=[15,24,27,34,37,40,41].includes(r);
 if(total)tag(calc,r,label);else value(calc,'C'+r,label);
 let a=f(calc,R(r));
 const free=[19,20,21].includes(r);
 a.formulas=[cols.map(c=>{
 let expr=r===7?expression:'IF('+(free?'OR(@7="可算",@7="无成交")':'@7="可算"')+','+expression+',"未估")';
 return '='+expr.replaceAll('@',c);
 })];a.format.horizontalAlignment='right';a.format.font.color=expression.includes("'参数'!")?green:dark;
 if(fmt)a.setNumberFormat([10,11,15,17,25,26,27,43,44,45,46].includes(r)?precise:fmt); if(fmt===pct)f(calc,wide(r)).format.font.italic=true;
 if([27,41,43,44,45,46].includes(r))a.conditionalFormats.addCustom('AND(ISNUMBER(D'+r+'),D'+r+'<0)',fix);
}
f(calc,R(40)).conditionalFormats.addCustom('D40="不可达"',fix);f(calc,R(7)).conditionalFormats.addCustom('D7<>"可算"',fix);
note(calc,'C48','无解表示首单贡献不为正。未估表示未成交或当前参数需修正。工时为零时不估算产能。');
heading(front,6,['项目','试价 £','CAC £','毛利率','年毛利 LTV','首单贡献','月固定成本','打平人数','月产能','小时 / 客','产能内打平']);
const cross=[8,24,16,17,27,34,37,39,38,40];
for (const [i,c] of cols.entries()){
 const r=7+i;value(front,'C'+r,main[i].opportunity_id+'   '+main[i].product);
 f(front,R(r)).formulas=[cross.map(n=>"='测算'!"+c+n)];let a=f(front,wide(r));
 a.format.rowHeight=23;if(i%2===0)a.format.fill=sub;
}
for (const [i,fmt] of [money,money,pct,money,precise,money,num,num,dec,null].entries()){
 const a=f(front,cols[i]+'7:'+cols[i]+'16'); if(fmt)a.setNumberFormat(fmt);a.format.horizontalAlignment='right'; if(fmt===pct)a.format.font.italic=true;
}
f(front,'H7:H16').format.fill='#D9F1EA';f(front,'H7:H16').format.font.bold=true;f(front,'H7:H16').conditionalFormats.addCustom('AND(ISNUMBER(H7),H7<0)',fix);
f(front,'M7:M16').conditionalFormats.addCustom('M7="不可达"',fix);
f(front,'M7:M16').conditionalFormats.addCustom('M7="未估"',fix);
note(front,'C17','打平人数按月计，含开发摊销。无解表示首单贡献不为正。若显示未估，请检查「参数」的首付人数与第 54 行。');
tag(front,19,'供货调价复核');
value(front,'D19','达到月度目标所需的新客数');
f(front,'C20:G20').values=[['每月目标 £','按票面','扣退费后','按全部成本','产能内结余']];
let a=f(front,'C20:G20');a.format.fill=ink;a.format.font.color='#FFFFFF';a.format.font.bold=true;a.format.horizontalAlignment='center';a.format.rowHeight=23;
for (const [i,t] of [100,1000,10000].entries()){
 const r=21+i;value(front,'C'+r,t);target(front,'C'+r,money,pos);
 const formulas=['ROUNDUP(C@/$D$7,0)',"ROUNDUP(C@/'测算'!$D$9,0)",'IF($H$7>0,ROUNDUP((C@+$I$7)/$H$7,0),"无解")','IF(AND(ISNUMBER(F@),ISNUMBER($K$7),F@<=$K$7),"可达","不可达")'];
 f(front,'D'+r+':G'+r).formulas=[formulas.map(x=>'=IF(AND(ISNUMBER(C'+r+'),C'+r+'>0,ISNUMBER($H$7)),'+x.replaceAll('@',r)+',"未估")')];
}
f(front,'D21:F23').setNumberFormat(num);f(front,'D21:G23').format.horizontalAlignment='right';f(front,'G21:G23').conditionalFormats.addCustom('G21="不可达"',fix);
value(front,'I20','满负荷月余额');formula(front,'J20',"'测算'!D41");f(front,'J20').setNumberFormat(money);f(front,'J20').format.font.bold=true;f(front,'J20').conditionalFormats.addCustom('AND(ISNUMBER(J20),J20<0)',fix);
note(front,'I21','产能内结余一列按扣除全部成本后的目标判断。');
note(front,'I22','若市场需求不足，单人产能不会变成实际销量。');
note(front,'I23','本表未计税，复购只进入 12 个月毛利 LTV。');
note(front,'C25','CAC 包括未成交线索的获客工时与现金。首单贡献已扣交付、支持和 CAC。全部成本再扣每月固定开支、维护与开发摊销。');
note(front,'C26','提高「参数」G4 的本人时薪，或修改某一项目第 23 至 25 行的获客分钟，检查成本变化。三种情景的同时对照见 financial_scenarios.csv。');
const check=(truth,t)=>{if(!truth)throw new Error(t)};
let count=0;
function val(s,a){return f(s,a).values[0][0]}
function verifycase(k){
 value(front,'D4',k); wb.recalculate();
 for (let [i,c] of cols.entries()){
 const target=result.find(x=>x.opportunity_id===main[i].opportunity_id&&x.scenario===cases[k-1]);
 for (let [r,_,__,fmt,key] of specs){
 if(!key)continue;
 let n=val(calc,c+r), t=target[key];
 if(!isNaN(+t)){ if(fmt===pct)n*=100;check(typeof n==='number'&&Math.abs(n-(+t))<0.000051,'case '+k+' '+c+r+' actual '+n+' expected '+t+' '+key);}
 else check(n===t,'case '+k+' '+c+r+' actual '+n+' expected '+t);
 count++;
 }
 for(let [j,num] of cross.entries()){check(val(front,cols[j]+(i+7))===val(calc,c+num),'link '+i+' '+j);count++}
 }
}
for (const k of [1,3,2])verifycase(k);
console.log('scenario comparison count',count);
const prior=val(ass,'M24');value(ass,'M24',prior+60);wb.recalculate();check(Math.abs(val(front,'H16')-(2.315-10))<0.01,'later driver '+val(front,'H16'));value(ass,'M24',prior);
const orig=val(ass,'D19');f(ass,'D19').clear({applyTo:'contents'});wb.recalculate();
check(typeof val(front,'H7')==='number','unselected blank');
value(front,'D4',1);wb.recalculate();check(val(front,'H7')==='未估','selected blank '+val(front,'H7')+' '+val(ass,'D18'));
value(ass,'D19',0);wb.recalculate();check(val(ass,'D54')==='无成交'&&val(front,'H7')==='未估','actual zero');
value(ass,'D19',orig);value(front,'D4',2);value(ass,'G4',30);wb.recalculate();
check(Math.abs(val(front,'H7')-0.165)<0.00001,'hourly');value(ass,'G4',20);
for(const k of [1,3,2])verifycase(k);
wb.recalculate();
console.log('checked after restore',count);
console.log('targets',f(front,'C21:G23').values,'at cap',val(front,'J20'));
for(const r of ['决策!C6:M16','参数!C18:M25','测算!C27:M27']){
 const inspect=await wb.inspect({kind:'table',range:r,include:'values,formulas',tableMaxRows:12,tableMaxCols:12,maxChars:2400});
 await fs.writeFile('work/check-'+r.split('!')[0]+'.txt',inspect.ndjson);
}
const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:300},summary:'错误检查'});
console.log(errors.ndjson.slice(0,450));
check(!errors.ndjson.match(/#REF!|#DIV\/0!|#VALUE!|#NAME\?|#N\/A|#NUM!|#NULL!|#SPILL!|#CALC!/),'formula errors');
for(const [s,r,name] of [[front,'A1:M27','summary'],[ass,'A1:M26','controls'],[ass,'A47:M64','notes'],[calc,'A1:M47','eq']]){
 const img=await wb.render({sheetName:s.name,range:r,scale:1,format:'png'});await fs.writeFile('work/model-'+name+'.png',new Uint8Array(await img.arrayBuffer()));
}
const xlsx=await SpreadsheetFile.exportXlsx(wb);
await xlsx.save(files+'decision_model.xlsx');
