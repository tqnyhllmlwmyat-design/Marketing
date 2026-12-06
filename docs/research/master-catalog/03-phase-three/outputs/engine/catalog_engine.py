"""Phase III local reference engine. No production publishing, external services or approvals."""
from pathlib import Path
from decimal import Decimal, InvalidOperation
from datetime import datetime
import csv, json, re, unicodedata, threading
ROOT=Path(__file__).resolve().parents[1]
def rows(name,root=ROOT):
    with (root/'common'/f'{name}.csv').open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def load(name,root=ROOT):return json.loads((root/name).read_text(encoding='utf-8'))
def norm(v):return ' '.join(unicodedata.normalize('NFKC',str(v)).casefold().split())
def number(v):
    if isinstance(v,bool) or not isinstance(v,(int,float,str,Decimal)):raise ValueError('not numeric')
    try:d=Decimal(str(v))
    except InvalidOperation:raise ValueError('not numeric')
    if not d.is_finite():raise ValueError('not finite')
    return d
def valid_gtin(v):
    return isinstance(v,str) and bool(re.fullmatch(r'[0-9]{8}|[0-9]{12}|[0-9]{13}|[0-9]{14}',v)) and len(set(v))>1 and (sum(int(x)*(3 if i%2==0 else 1) for i,x in enumerate(v[-2::-1]))+int(v[-1]))%10==0
def valid_isbn(v):
    if not isinstance(v,str):return False
    v=v.replace('-','').replace(' ','')
    if len(v)==13:return v.startswith(('978','979')) and valid_gtin(v)
    if not re.fullmatch(r'[0-9]{9}[0-9Xx]',v):return False
    return sum((10-i)*(10 if c in 'Xx' else int(c)) for i,c in enumerate(v))%11==0
def res(state,reason):return {'state':state,'reason':reason}
class Catalog:
    def __init__(self,root=ROOT):
        self.root=Path(root); self.data={n:rows(n,self.root) for n in ('departments','categories','product_types','attribute_definitions','resolved_type_attributes','type_attribute_map','measurement_units','filter_definitions','filter_applicability','keywords','synonyms','translations','brands','colors','materials','countries','conditions','roles_permissions','tags','external_taxonomy_mappings','dictionary_registry','manufacturers','models')}
        self.attr={x['attribute_id']:x for x in self.data['attribute_definitions']};self.units={x['unit_id']:x for x in self.data['measurement_units']};self.pt={x['product_type_id']:x for x in self.data['product_types']};self.bind={(x['product_type_id'],x['attribute_id']):x for x in self.data['resolved_type_attributes']};self.rules={x['validation_rule_id']:x for x in load('common/validation_rules.json',self.root)['rules']};self.scopes={x['product_type_id']:x for x in csv.DictReader((self.root/'phase3_audit/product_scope_review.csv').open(encoding='utf-8'))}
        self.dicts={n:{x[k] for x in self.data[n]} for n,k in [('brands','brand_id'),('colors','color_id'),('materials','material_id'),('countries','country_id'),('conditions','condition_id')]}
        self.dicts['countries']|={x['iso2'] for x in self.data['countries']}
        self.dicts['conditions']={'CND-01','CND-02','new','used'}
        self.filter_scope={(x['department_id'],x['filter_id']) for x in self.data['filter_applicability']}
    def validate(self,attr_id,value,pt_id=None,layer=None):
        a=self.attr.get(attr_id)
        if not a:return res('FAIL','unknown attribute')
        b=self.bind.get((pt_id,attr_id)) if pt_id else None
        if pt_id and not b:return res('FAIL','not applicable to type')
        a=b or a
        if layer and layer!=a['layer']:return res('FAIL','wrong layer')
        t=a['data_type'];d=a['allowed_unit_dimension'];ref=a['dictionary_ref'];review=[]
        if b and b['scope_review']=='true':review.append('proposed scope requires review')
        try:
            if attr_id=='ATTR-0006':
                if not valid_gtin(value):raise ValueError('invalid GTIN checksum or format')
            elif attr_id=='ATTR-0007':
                if not isinstance(value,str) or not value.strip() or any(ord(c)<32 for c in value):raise ValueError('invalid MPN')
            elif t in ('measurement','range'):
                if not isinstance(value,dict):raise ValueError('explicit measurement object required')
                u=self.units.get(value.get('unit_id'))
                if not u:raise ValueError('unknown unit')
                if d not in ('none','contextual_or_none','') and u['dimension_key']!=d:raise ValueError('incompatible dimension')
                if d in ('none','contextual_or_none',''):review.append('unit dimension requires confirmation')
                vals=[number(value[k]) for k in (('min','max') if t=='range' else ('value',))]
                if t=='range' and vals[0]>vals[1]:raise ValueError('reversed range')
                if any(v<0 for v in vals) and d!='temperature':raise ValueError('negative measurement')
                if d in ('length','mass','volume','digital_storage','power','frequency','count') and any(v<=0 for v in vals):raise ValueError('nonpositive measurement')
            elif t=='boolean':
                if type(value) is not bool:raise ValueError('boolean required')
            elif t=='integer':
                if type(value) is not int:raise ValueError('integer required')
                if d not in ('temperature',) and value<0:raise ValueError('negative integer')
            elif t=='decimal':number(value)
            elif t in ('structured_object','localized_text'):
                if not isinstance(value,dict) or not value:raise ValueError('nonempty object required')
                if t=='localized_text' and not all(isinstance(value.get(k),str) and value[k].strip() for k in ('ar','am','en')):raise ValueError('three translations required')
                if t=='structured_object':
                    json.dumps(value,allow_nan=False);review.append('domain-specific object schema requires review')
            elif t in ('multi_reference','multi-reference'):
                if not isinstance(value,list) or not value or any(not isinstance(v,str) or not v.strip() for v in value) or len(set(value))!=len(value):raise ValueError('unique nonempty list required')
                if ref=='materials.csv':
                    if not set(value)<=self.dicts['materials']:review.append('new central material requires review')
                else:review.append('dynamic reference scheme')
            elif t in ('enum_reference','enum/reference','enum_open','enum_or_reference','relation','string'):
                if not isinstance(value,str) or not value.strip():raise ValueError('nonempty string required')
                k=ref.removesuffix('.csv')
                if k=='conditions' and value not in self.dicts[k]:return res('REVIEW','condition outside approved launch scope')
                if k in self.dicts and value not in self.dicts[k]:review.append('new central reference requires review')
                elif t!='string' and k not in self.dicts:review.append('dynamic reference scheme')
                if re.search(r'\bisbn\b',a['label_en'],re.I) and not valid_isbn(value):raise ValueError('ISBN checksum or format')
                if a['validation_rule_id']=='VR-0016':review.append('hardware compatibility requires authoritative model evidence')
            else:return res('REVIEW','unsupported domain type '+t)
        except (ValueError,KeyError,TypeError,InvalidOperation) as e:return res('FAIL',str(e))
        return res('REVIEW' if review else 'PASS','; '.join(review) if review else 'local shape/reference check only')
    def allowed_filters(self,dept):return sorted(f for d,f in self.filter_scope if d==dept)
    def lexical(self,q,dept=None):
        q=norm(q);ids=set()
        if not q:return []
        for x in self.data['keywords']:
            if (not dept or x['department_id']==dept) and x['scope_id'] in self.pt and x['activation_status']=='CANONICAL_LABEL_CANDIDATE' and q in {norm(x[k]) for k in ('term_ar','term_en')}:ids.add(x['scope_id'])
        for x in self.data['synonyms']:
            if x['activation_status'] in ('CANONICAL_LABEL_ONLY','CURATED_LEXICAL_CANDIDATE') and (not dept or x['department_scope']==dept) and x['context_scope'] in self.pt and q in {norm(t) for k in ('variants_ar','variants_en') for t in x[k].split(' | ') if t.strip()}:ids.add(x['context_scope'])
        return sorted(ids)
    def admission(self,pt_id,facts,condition):
        if pt_id not in self.pt:return res('FAIL','unknown type')
        if any(facts.get(k) is True for k in ('food','beverage','drug','supplement','cosmetic','perfume','industrial_liquid','industrial_oil','chemical_cleaner','animal_feed','live_plant','seed','adhesive','paint','medical','digital','service','subscription','hazardous','expiry_required','special_storage','refrigeration_required','prohibited')):return res('FAIL','excluded launch goods or services')
        if any(facts.get(k) is False for k in ('physical','storable','shippable')):return res('FAIL','physical/storable/shippable required')
        if condition not in ('CND-01','CND-02','new','used'):return res('REVIEW','condition not approved')
        if self.scopes[pt_id]['scope_status']=='HOLD_BOUNDARY_REVIEW':return res('REVIEW','boundary hold')
        if not all(facts.get(k) is True for k in ('physical','storable','shippable')):return res('REVIEW','missing eligibility evidence')
        return res('REVIEW','candidate taxonomy and product require owner review; no automatic publication')
    def permission(self,role,action,resource,*,account_active=False,merchant_verified=False,mfa=False,store=None,assigned_stores=(),own_store=None,customer_self=False,admin_authorized=False):
        matches=[x for x in self.data['roles_permissions'] if (x['actor_role'],x['action'],x['resource'])==(role,action,resource)]
        if not matches or any(x['allow_or_deny']!='ALLOW' for x in matches):return False
        for x in matches:
            c=x['condition'];s=x['tenant_scope']
            if c!='unauthenticated' and not account_active:continue
            if c=='verified_merchant_2fa' and not (merchant_verified and mfa):continue
            if c=='admin_2fa_required' and not (mfa and admin_authorized):continue
            if s=='own_store_only' and (not store or store!=own_store):continue
            if s=='assigned_store_only' and (not store or store not in assigned_stores):continue
            if s=='customer_self' and not customer_self:continue
            return True
        return False

def search(masters,variants,offers,query,*,usd_to_etb=None):
    """Synthetic contract: exact matching within one variant + offer + stock location. ETB comparison only."""
    mi={x['master_product_id']:x for x in masters};vi={x['variant_id']:x for x in variants};found={}
    reserved={'department_id','city','region','max_price_etb','min_price_etb','condition_id','brand_id','sort','min_qty'}
    for o in offers:
        if o.get('condition_id') not in ('CND-01','CND-02'):continue
        m=mi.get(o['master_product_id']);v=vi.get(o['variant_id'])
        if not m or not v or v['master_product_id']!=m['master_product_id']:continue
        if query.get('department_id') and m['department_id']!=query['department_id']:continue
        if query.get('brand_id') and m.get('brand_id') not in query['brand_id']:continue
        if query.get('condition_id') and o['condition_id'] not in query['condition_id']:continue
        if any(v['axes'].get(k) not in (vals if isinstance(vals,list) else [vals]) for k,vals in query.items() if k not in reserved):continue
        if not any(l.get('qty',0)>=query.get('min_qty',1) and (not query.get('city') or l.get('city')==query['city']) and (not query.get('region') or l.get('region')==query['region']) for l in o.get('stock_locations',[])):continue
        p=number(o['price']);currency=o['currency']
        if p<0:continue
        if currency=='USD':
            if usd_to_etb is None or number(usd_to_etb)<=0:continue
            p*=number(usd_to_etb)
        elif currency!='ETB':continue
        if 'max_price_etb' in query and p>number(query['max_price_etb']):continue
        if 'min_price_etb' in query and p<number(query['min_price_etb']):continue
        g=found.setdefault(m['master_product_id'],{'master_product_id':m['master_product_id'],'offers':[]})
        g['offers'].append({'offer_id':o['offer_id'],'variant_id':v['variant_id'],'price_etb':str(p)})
    for g in found.values():g['offers'].sort(key=lambda o:(number(o['price_etb']),o['offer_id']));g['min_price_etb']=g['offers'][0]['price_etb']
    return sorted(found.values(),key=lambda g:((-1 if query.get('sort')=='price_desc' else 1)*number(g['min_price_etb']),g['master_product_id']))
def match_candidate(a,b):
    if a.get('product_type_id')!=b.get('product_type_id') or a.get('axes')!=b.get('axes'):return res('REVIEW','different type or variant identity; do not merge')
    if a.get('brand_id') and b.get('brand_id') and a['brand_id']!=b['brand_id']:return res('REVIEW','brand conflict')
    ga,gb=a.get('gtin'),b.get('gtin')
    if ga and gb:
        if ga==gb and valid_gtin(ga) and a.get('gtin_assignment_verified') and b.get('gtin_assignment_verified'):return res('CANDIDATE','verified assignment and matching axes; human review')
        return res('REVIEW','GTIN mismatch or unverified assignment')
    if a.get('brand_id') and a.get('brand_id')==b.get('brand_id') and a.get('mpn') and a.get('mpn')==b.get('mpn') and a.get('specs') and a.get('specs')==b.get('specs'):return res('CANDIDATE','brand + MPN + factual specs; human review')
    return res('REVIEW','insufficient identity evidence; merchant SKU not global')
class StockLedger:
    """In-memory single-process simulation, not durable inventory or production routing."""
    def __init__(self):self.state={};self.events={};self.reservations={};self.lock=threading.RLock()
    def update(self,key,qty,event_id,ts):
        if not isinstance(key,tuple) or len(key)!=3 or not all(key) or type(qty)is not int or qty<0:return 'INVALID'
        try:t=datetime.fromisoformat(ts.replace('Z','+00:00'));assert t.tzinfo is not None
        except (ValueError,AssertionError,AttributeError):return 'INVALID'
        payload=(key,qty,t)
        with self.lock:
            if event_id in self.events:return 'DUPLICATE' if self.events[event_id]==payload else 'CONFLICT'
            if key in self.state and t<=self.state[key][1]:return 'STALE'
            reserved=sum(q for k,q in self.reservations.values() if k==key)
            if qty<reserved:return 'RESERVATION_CONFLICT'
            self.state[key]=(qty,t);self.events[event_id]=payload;return 'APPLIED'
    def reserve(self,key,qty,rid):
        with self.lock:
            if rid in self.reservations:return 'DUPLICATE' if self.reservations[rid]==(key,qty) else 'CONFLICT'
            if type(qty)is not int or qty<=0:return 'INVALID'
            total=self.state.get(key,(0,None))[0];reserved=sum(q for k,q in self.reservations.values() if k==key)
            if total-reserved<qty:return 'INSUFFICIENT'
            self.reservations[rid]=(key,qty);return 'RESERVED'
    def release(self,rid):
        with self.lock:return 'RELEASED' if self.reservations.pop(rid,None) else 'NOT_FOUND'
