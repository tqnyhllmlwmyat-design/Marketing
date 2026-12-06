"""Selected Phase II edge cases, executed against local synthetic contracts. Other cases explicitly open."""
from pathlib import Path
import sys,csv,json
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'engine'))
from catalog_engine import Catalog, search, valid_isbn, match_candidate
c=Catalog(ROOT); cases={}
def edge(id,fn,note):
    try:assert fn();cases[id]={'status':'PASS_LOCAL_CONTRACT','evidence':note}
    except Exception as e:cases[id]={'status':'FAIL_LOCAL_CONTRACT','evidence':note+': '+repr(e)}
def reject(pt,*keys):return all(c.admission(pt,{k:True},'new')['state']=='FAIL' for k in keys)
def test_cross(d,a,b,q):
 m=[{'master_product_id':'M','department_id':d}];v=[{'variant_id':f'V{i}','master_product_id':'M','axes':ax} for i,ax in enumerate((a,b))];o=[{'offer_id':f'O{i}','master_product_id':'M','variant_id':f'V{i}','condition_id':'CND-01','currency':'ETB','price':p,'stock_locations':[{'qty':1,'city':ct}]} for i,(p,ct) in enumerate(((25000,'Addis Ababa'),(35000,'Dire Dawa')))];return not search(m,v,o,q)
edge('EC-CAT01-02',lambda:test_cross('CAT-01',{'color':'red','storage':64},{'color':'blue','storage':128},{'color':['red'],'storage':[128]}),'Red 64 + Blue 128; incompatible pair absent')
edge('EC-CAT01-03',lambda:test_cross('CAT-01',{}, {},{'max_price_etb':28000,'city':'Dire Dawa'}),'25000 Addis + 35000 Dire Dawa; no cross-offer match')
edge('EC-CAT01-04',lambda:reject('PT-01-000001','digital','service','subscription'),'Explicit product facts classified as excluded; no text auto-classification claim')
edge('EC-CAT01-05',lambda:reject('PT-01-000020','hazardous'),'Hazardous battery classification supplied as fact, rejected; not an independent IATA certification')
edge('EC-CAT01-07',lambda:c.admission('PT-01-000001',{},'refurbished')['state']=='REVIEW','Unapproved refurbished condition held')
edge('TST-06-002',lambda:test_cross('CAT-06',{'size':42,'color':'red'},{'size':43,'color':'black'},{'size':[43],'color':['red']}),'Per-variant intersection')
edge('TST-06-004',lambda:reject('PT-06-000015','medical'),'Medical fact rejects footwear offer; no legal classification certification')
edge('TST-06-012',lambda:reject('PT-06-000016','adhesive','paint'),'Excluded adhesive/paint facts')
edge('EC-07-008',lambda:test_cross('CAT-07',{'color':'red','size':20},{'color':'black','size':28},{'color':['red'],'size':[28]}),'Synthetic scoped cross-variant negative; original expected cell blank, this is a proposed assertion')
edge('EC-08-008',lambda:test_cross('CAT-08',{'material':'18K','size':6},{'material':'925','size':8},{'material':['18K'],'size':[8]}),'Gold size 6 vs silver size 8; original expected cell blank, proposed assertion')
edge('EC-09-008',lambda:test_cross('CAT-09',{'color':'red','size':105},{'color':'black','size':115},{'color':['red'],'size':[115]}),'Red 105 vs black 115; original expected cell blank, proposed assertion')
edge('TST-10-003',lambda:reject('PT-10-000007','medical'),'Medical flag; original expected cell blank, proposed assertion')
edge('EC-CAT11-06',lambda:test_cross('CAT-11',{'size':'queen','color':'white'},{'size':'king','color':'gray'},{'size':['king'],'color':['white']}),'White Queen vs Gray King; no match')
edge('EC-CAT11-08',lambda:reject('PT-11-000013','medical','chemical_cleaner'),'Excluded medical or liquid chemical components flagged')
edge('EDGE-15-004',lambda:reject('PT-15-000001','medical'),'Medical fact blocks; original expected cell blank, proposed assertion')
edge('TST-16-001',lambda:reject('PT-16-000012','digital','subscription'),'Digital voucher/service blocked')
edge('EC-17-007',lambda:test_cross('CAT-17',{'age':'0–3M','color':'pink'},{'age':'12–18M','color':'blue'},{'age':['12–18M'],'color':['pink']}),'Cross-variant test; original expected cell blank, proposed assertion')
edge('EC-18-003',lambda:reject('PT-18-000003','digital','service'),'Digital book/access service blocked; proposed assertion')
edge('EC-18-005',lambda:not valid_isbn('9780306406158') and match_candidate({'product_type_id':'PT-18-000003','axes':{'edition':9}},{'product_type_id':'PT-18-000003','axes':{'edition':10}})['state']=='REVIEW','Invalid ISBN and edition mismatch; proposed assertion')
edge('EC-18-008',lambda:test_cross('CAT-18',{'size':'A4','gsm':80},{'size':'A3','gsm':100},{'size':['A4'],'gsm':[100]}),'A4 80 vs A3 100; proposed assertion')
edge('EC-19-003',lambda:reject('PT-19-000016','medical'),'Medical fact blocks; proposed assertion')
edge('TST-20-003',lambda:reject('PT-20-000005','digital'),'Digital gift card/PDF fact blocks; proposed assertion')
edge('TST-20-005',lambda:reject('PT-20-000013','service'),'Service fact blocks; proposed assertion')
edge('TST-20-007',lambda:not any(x['label_ar'] in ('اللون','الخامة','عدد القطع') for x in c.data['filter_definitions'] if x['filter_id'] in c.allowed_filters('CAT-20')),'Proposed assertion: no unauthorized specialized filter')
rows=[]
for p in sorted((ROOT/'departments').glob('*/11_EDGE_CASES_AND_TESTS.csv')):
 for x in csv.DictReader(p.open(encoding='utf-8')):
  result=cases.get(x['test_id'],{'status':'NOT_RUN_PHASE3','evidence':'Requires a separate specific contract, domain evidence, human judgment or live environment; not considered passed.'});rows.append({'department_id':p.parent.name,'test_id':x['test_id'],'phase2_status':x['status'],'original_expected_present':str(bool(x['expected_result'].strip())).lower(),'phase3_status':result['status'],'phase3_evidence':result['evidence']})
counts={s:sum(x['phase3_status']==s for x in rows) for s in ('PASS_LOCAL_CONTRACT','FAIL_LOCAL_CONTRACT','NOT_RUN_PHASE3')}
if '--write-report' in sys.argv:
 with (ROOT/'phase3_audit/edge_case_status.csv').open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 (ROOT/'qa/phase3_edge_case_results.json').write_text(json.dumps({'counts':counts,'cases':cases,'note':'Synthetic prototype only; original missing expected results are proposed assertions'},ensure_ascii=False,indent=2)+'\n')
print(counts);sys.exit(counts['FAIL_LOCAL_CONTRACT']>0)
