"""Run with python tests/run_phase3_tests.py. No network, no writes by default."""
import sys,json,copy,csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'engine'))
from catalog_engine import Catalog, valid_gtin, valid_isbn, search, match_candidate, StockLedger, load
from integrity import check
c=Catalog(ROOT); results=[]
def test(name,fn,kind='functional'):
    try:assert fn();results.append({'id':name,'kind':kind,'status':'PASS'})
    except Exception as e:results.append({'id':name,'kind':kind,'status':'FAIL','error':repr(e)})
for k,v in check(c).items():test(k,lambda v=v:v['passed'],'integrity')
# Exercise every attribute's valid shape and invalid shape, but not semantic correctness.
shape=[]
for aid,a in c.attr.items():
    t=a['data_type'];dim=a['allowed_unit_dimension'];ref=a['dictionary_ref'];u=a['unit_id'] or next((u for u,x in c.units.items() if x['dimension_key']==dim),'UOM-008')
    if aid=='ATTR-0006':v='4006381333931'
    elif t in ('measurement','range'):v={'unit_id':u,**({'min':1,'max':2} if t=='range' else {'value':1})}
    elif t=='boolean':v=True
    elif t=='integer':v=1
    elif t=='decimal':v=1.25
    elif t=='localized_text':v={'ar':'اختبار','am':'ሙከራ','en':'test'}
    elif t=='structured_object':v={'example':1}
    elif t in ('multi_reference','multi-reference'):v=['MAT-001'] if ref=='materials.csv' else ['TEST']
    elif 'isbn' in a['label_en'].lower():v='9780306406157'
    elif ref=='brands.csv':v='BRD-0001'
    elif ref=='conditions.csv':v='CND-01'
    elif ref=='colors.csv':v='CLR-001'
    elif ref=='countries.csv':v='CTR-ET'
    else:v='TEST'
    pos=c.validate(aid,v);neg=c.validate(aid,None);shape.append({'attribute_id':aid,'data_type':t,'positive':pos,'negative':neg})
    test('shape_'+aid,lambda p=pos,n=neg:p['state'] in ('PASS','REVIEW') and n['state']=='FAIL','attribute_shape')
# Concrete contracts on synthetic data.
M=load('examples/master_products.json');V=load('examples/variants.json');O=load('examples/merchant_offers.json')
test('same_variant_AND',lambda:not search(M,V,O,{'color':['CLR-008'],'storage_gb':[128]},usd_to_etb=120))
test('same_offer_city_price',lambda:not search(M,V,O,{'max_price_etb':30000,'city':'Bole'},usd_to_etb=120))
test('dedup_two_merchants',lambda:len(search(M,V,O,{'color':['CLR-007'],'storage_gb':[128]},usd_to_etb=120))==1 and len(search(M,V,O,{'color':['CLR-007'],'storage_gb':[128]},usd_to_etb=120)[0]['offers'])==2)
test('OR_within_facet',lambda:len(search(M,V,O,{'color':['CLR-007','CLR-008']},usd_to_etb=120)[0]['offers'])==3)
test('price_currency_sort',lambda:[x['offer_id'] for x in search(M,V,O,{},usd_to_etb=120)[0]['offers']]==['OFR-EX-000003','OFR-EX-000001','OFR-EX-000004','OFR-EX-000002'])
test('missing_rate_no_usd',lambda:all(x['offer_id']!='OFR-EX-000004' for x in search(M,V,O,{})[0]['offers']))
test('same_stock_location',lambda:not search(M,V,O,{'region':'Oromia','city':'Bole'},usd_to_etb=120))
test('wrong_variant_master',lambda:not search(M,V,[dict(O[0],master_product_id='MP-EX-000002')],{},usd_to_etb=120))
test('gtin_positive',lambda:valid_gtin('4006381333931'))
test('gtin_bad_checksum',lambda:not valid_gtin('4006381333932'))
test('gtin_nonascii',lambda:not valid_gtin('٤٠٠٦٣٨١٣٣٣٩٣١'))
test('isbn_positive',lambda:valid_isbn('9780306406157') and valid_isbn('0306406152'))
test('isbn_negative',lambda:not valid_isbn('9780306406158'))
test('power_vs_energy',lambda:c.validate(next(a for a,x in c.attr.items() if x['data_type']=='measurement' and x['allowed_unit_dimension']=='power'),{'value':50,'unit_id':'UOM-004'})['state']=='FAIL')
test('gb_gib_not_same_factor',lambda:c.units['UOM-001']['si_factor']!=c.units['UOM-002']['si_factor'])
test('invalid_brand_review',lambda:c.validate('ATTR-0001','UNREGISTERED')['state']=='REVIEW')
test('refurbished_review',lambda:c.validate('ATTR-0002','refurbished')['state']=='REVIEW')
test('wrong_layer',lambda:c.validate('ATTR-0002','new',layer='master')['state']=='FAIL')
test('guest_read',lambda:c.permission('Guest','read_catalog','catalog'))
test('guest_cart',lambda:c.permission('Guest','add_to_cart','cart'))
test('guest_checkout_deny',lambda:not c.permission('Guest','complete_checkout','order_checkout'))
test('unknown_role_deny',lambda:not c.permission('UNKNOWN','read_catalog','catalog'))
kw=dict(account_active=True,merchant_verified=True,mfa=True,store='A',own_store='A')
test('owner_own_store',lambda:c.permission('Store_Owner','edit_price_stock','offer_inventory',**kw))
test('cross_store_deny',lambda:not c.permission('Store_Owner','edit_price_stock','offer_inventory',**dict(kw,store='B')))
test('no_2fa_deny',lambda:not c.permission('Store_Owner','edit_price_stock','offer_inventory',**dict(kw,mfa=False)))
test('unverified_merchant_deny',lambda:not c.permission('Store_Owner','edit_price_stock','offer_inventory',**dict(kw,merchant_verified=False)))
test('inactive_account_deny',lambda:not c.permission('Store_Owner','edit_price_stock','offer_inventory',**dict(kw,account_active=False)))
test('merchant_no_central_approve',lambda:not c.permission('Store_Owner','approve_central_item','mdm_central',**kw))
test('digital_exclusion',lambda:c.admission('PT-01-000001',{'digital':True},'new')['state']=='FAIL')
test('hazardous_exclusion',lambda:c.admission('PT-01-000009',{'hazardous':True},'new')['state']=='FAIL')
test('candidate_never_publish',lambda:c.admission('PT-01-000001',{'physical':True,'storable':True,'shippable':True},'new')['state']=='REVIEW')
test('boundary_hold',lambda:c.admission('PT-01-000009',{'physical':True,'storable':True,'shippable':True},'new')['reason']=='boundary hold')
test('exact_lexical',lambda:'PT-01-000001' in c.lexical('Smartphone','CAT-01') and not c.lexical('Smartphone','CAT-05'))
test('unapproved_synonym_no_transitive',lambda:not c.lexical('unseen substring test'))
identity={'product_type_id':'PT-01-000001','brand_id':'BRD-0001','axes':{'storage':128},'gtin':'4006381333931','gtin_assignment_verified':True}
test('same_identity_candidate_only',lambda:match_candidate(identity,identity)['state']=='CANDIDATE')
test('different_variant_no_merge',lambda:match_candidate(identity,dict(identity,axes={'storage':64}))['state']=='REVIEW')
test('unverified_gtin_no_merge',lambda:match_candidate(identity,dict(identity,gtin_assignment_verified=False))['state']=='REVIEW')
test('sku_not_global',lambda:match_candidate({'product_type_id':'PT-01-000001','sku':'S1'},{'product_type_id':'PT-01-000001','sku':'S1'})['state']=='REVIEW')
stock=StockLedger();key=('M1','SKU1','LOC1');stamp='2026-01-01T00:00:00Z'
test('inventory_apply',lambda:stock.update(key,5,'E1',stamp)=='APPLIED')
test('inventory_idempotency',lambda:stock.update(key,5,'E1',stamp)=='DUPLICATE')
test('inventory_event_conflict',lambda:stock.update(key,6,'E1',stamp)=='CONFLICT')
test('inventory_stale',lambda:stock.update(key,5,'E2','2025-01-01T00:00:00Z')=='STALE')
test('inventory_reserve',lambda:stock.reserve(key,4,'R1')=='RESERVED')
test('inventory_no_oversell',lambda:stock.reserve(key,2,'R2')=='INSUFFICIENT')
test('inventory_merchant_isolation',lambda:stock.reserve(('M2','SKU1','LOC1'),1,'R3')=='INSUFFICIENT')
test('inventory_conflict_with_reservations',lambda:stock.update(key,3,'E3','2026-01-02T00:00:00Z')=='RESERVATION_CONFLICT')
test('inventory_release',lambda:stock.release('R1')=='RELEASED' and stock.release('R1')=='NOT_FOUND')
# Mutation tests use independent copies of loaded candidate data.
def mutation(label,alter,expected):
    def run():
        z=copy.deepcopy(c);alter(z);return not check(z)[expected]['passed']
    test(label,run,'mutation')
mutation('mut_duplicate_category',lambda z:z.data['categories'].append(dict(z.data['categories'][0])),'unique_categories')
mutation('mut_level4',lambda z:z.data['categories'][0].update(level='4'),'taxonomy_levels_and_parents')
mutation('mut_orphan_parent',lambda z:z.data['categories'][0].update(parent_id='MISSING'),'taxonomy_levels_and_parents')
mutation('mut_cross_dept_type',lambda z:next(iter(z.pt.values())).update(department_id='CAT-20'),'product_type_parent')
mutation('mut_duplicate_binding',lambda z:z.data['resolved_type_attributes'].append(dict(z.data['resolved_type_attributes'][0])),'binding_pairs_unique')
mutation('mut_missing_keyword',lambda z:z.data.update(keywords=[x for x in z.data['keywords'] if x['scope_id']!='PT-01-000001']),'keywords_all_types')
mutation('mut_blank_translation',lambda z:z.data['translations'][0].update(am=''),'translation_nonblank')
mutation('mut_bad_filter',lambda z:next(iter(z.bind.values())).update(approved_filter_ref='BAD'),'binding_filter_scope')
mutation('mut_bad_unit',lambda z:z.attr['ATTR-0008'].update(unit_id='BAD'),'units_fk')
mutation('mut_wrong_dimension',lambda z:z.attr['ATTR-0008'].update(unit_id='UOM-003'),'unit_dimensions')
mutation('mut_bad_rule',lambda z:z.attr['ATTR-0008'].update(validation_rule_id='BAD'),'rules_fk')
mutation('mut_external_export',lambda z:z.data['external_taxonomy_mappings'][0].update(export_allowed='true'),'no_external_unverified_export')
mutation('mut_auto_activation',lambda z:z.scopes['PT-01-000001'].update(activation_allowed='true'),'all_candidate_types_held_from_publication')
report={'scope':'Local candidate data, prototype contract and mutation tests; not production or human semantic certification','tests':results,'attribute_shape_details':shape,'counts':{k:{s:sum(x['kind']==k and x['status']==s for x in results) for s in ('PASS','FAIL')} for k in sorted(set(x['kind'] for x in results))}}
if '--write-report' in sys.argv:(ROOT/'qa/phase3_test_results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report['counts'],indent=2));print([x for x in results if x['status']=='FAIL']);sys.exit(any(x['status']=='FAIL' for x in results))
