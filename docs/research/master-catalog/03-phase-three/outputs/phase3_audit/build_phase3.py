from pathlib import Path
import csv,json,re,collections,hashlib,shutil,unicodedata, itertools, datetime, zipfile
W=Path('/mnt/data/phase3_work'); ORIGINAL=W/'MUTAZ_MASTER_CATALOG_PHASE2_REVIEW_CANDIDATE'; R=W/'MUTAZ_MASTER_CATALOG_PHASE3_REVIEW_CANDIDATE'
if R.exists(): shutil.rmtree(R)
shutil.copytree(ORIGINAL,R)
C=R/'common'; A=R/'phase3_audit'; A.mkdir(); (R/'engine').mkdir();
def rd(n,base=C): return list(csv.DictReader((base/n).open(encoding='utf-8-sig')))
def wr(n,rows,fields=None,base=C):
 p=base/n;p.parent.mkdir(parents=True,exist_ok=True); fields=fields or list(dict.fromkeys(k for x in rows for k in x));
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
def jread(p):return json.loads(p.read_text(encoding='utf-8'))
def jw(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def s(v):
 if v is None:return ''
 if isinstance(v,bool):return str(v).lower()
 if isinstance(v,list):return ' | '.join(s(z) for z in v)
 if isinstance(v,dict):return json.dumps(v,ensure_ascii=False,sort_keys=True)
 return str(v)
def key(v):return re.sub(r'[^a-z0-9]+','_',str(v).lower()).strip('_')
def norm(v):return ' '.join(unicodedata.normalize('NFKC',v).casefold().split())
def labels(x):
 d=x.get('labels') or {};return {l:s(d.get(l) or x.get('label_'+l) or x.get('name_'+l) or x.get(l) or '') for l in ['ar','am','en']}
def first(x,*ks):return next((x.get(k) for k in ks if x.get(k) not in (None,'',[])),None)
def append_md(p,txt):p.write_text(p.read_text(encoding='utf-8')+'\n\n'+txt+'\n',encoding='utf-8')
raw={f'CAT-{i:02}':jread(R/f'audit/agents/phase1_subagent_outputs/CAT-{i:02}.json') for i in range(1,21)}
# Local pinned reference archive. No network or GitHub access here.
with zipfile.ZipFile('/mnt/data/MUTAZ_PHASE2_COMPLETE_KIT.zip') as z:
 for n in z.namelist():
  if '/GitHub_snapshot/' in n and not n.endswith('/'):
   sub=n.split('/GitHub_snapshot/',1)[1];p=R/'reference_snapshot'/sub;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(n))
shutil.copy2('/mnt/data/Marketing_Project_Master_Protocol_AR (1).md',R/'reference_snapshot/PROJECT_PROTOCOL_AR.md')
shutil.copy2(ORIGINAL/'MANIFEST.json',A/'phase2_manifest_original.json')
old_manifest=jread(ORIGINAL/'MANIFEST.json'); checks=[{'path':x['path'],'ok':hashlib.sha256((ORIGINAL/x['path']).read_bytes()).hexdigest()==x['sha256']} for x in old_manifest['files']]; assert all(x['ok'] for x in checks)
jw(A/'input_integrity.json',{'verified_phase2_files':len(checks),'phase2_zip_sha256':hashlib.sha256(Path('/mnt/data/MUTAZ_MASTER_CATALOG_PHASE2_REVIEW_CANDIDATE.zip').read_bytes()).hexdigest(),'snapshot_source':'local supplied phase2 kit; not live','result':'PASS'})
# taxonomy
D=rd('departments.csv'); CAT=rd('categories.csv'); PT=rd('product_types.csv'); di={x['department_id']:x for x in D}; ci={x['category_id']:x for x in CAT}; pi={x['product_type_id']:x for x in PT}; nodes={**di,**ci,**pi}; ptd={d:[p for p in PT if p['department_id']==d] for d in di}; pkeys={d:{p['canonical_key']:p['product_type_id'] for p in ps} for d,ps in ptd.items()}
# All exact-scope candidates; deferred conflicts held, not removed or silently promoted.
scope_flags={'CAT-01':{'power_bank','replacement_mobile_battery','smartphone_gimbal_selfie_stick'},'CAT-03':{'cctv_security_camera','nvr_dvr_recorder_cctv_surveillance_kit','photography_lighting_flash_tripod_gimbal','surge_protector_avr_stabilizer_power_strip'},'CAT-05':{'netela_gabi_traditional_cotton_wrap'},'CAT-06':{'safety_protective_work_boots','safety_occupational_low_cut_shoes'},'CAT-12':{'home_decor_vase_clock_picture_frame_mirror','manual_broom_dustpan_wall_holder','spin_mop_twist_mop_squeegee_cleaning_bucket'},'CAT-13':{'power_tool_consumables_sealed_oem_battery_pack','safety_helmet_goggles_welding_shield','work_gloves_high_visibility_safety_vest','manual_electric_garden_tool','padlock_door_lock_hinge','fasteners_screws_bolts_anchors'},'CAT-15':{'bicycle_mountain_road_hybrid_youth','cycling_helmet_bike_pump_bike_light','camping_tent','sleeping_bag_camping_mat','trekking_pole_sports_hydration_bottle'},'CAT-16':{'video_game_consoles_handhelds','game_controllers_vr_headsets','physical_video_game_discs_cartridges','modern_musical_instruments','ethiopian_traditional_musical_instruments'},'CAT-19':{'dental_water_flosser_oral_irrigator','personal_bathroom_weight_scale_non_medical','manual_massage_roller_bath_sponge_brush'},'CAT-20':{'ethiopian_cultural_handicraft_souvenir','cake_toppers_birthday_candles','curated_physical_gift_set_hamper'}}
flags=[]
for p in PT:
 flag=p['canonical_key'] in scope_flags.get(p['department_id'],set());flags.append({'product_type_id':p['product_type_id'],'department_id':p['department_id'],'label_en':p['label_en'],'scope_status':'HOLD_BOUNDARY_REVIEW' if flag else 'CANDIDATE_NOT_APPROVED','basis':'Potential intersection with deferred department, hazardous shipment, medical or mixed bundles; see baseline and raw evidence' if flag else 'Proposed tree; product-level acceptance still required','activation_allowed':'false'})
wr('product_scope_review.csv',flags,base=A)
# Recover labels and semantics from source raw records; retain stable IDs; record aliases.
T=rd('tags.csv'); CL=jread(C/'collections.json'); aliases=[]; restor=[]
for d,x in raw.items():
 for typ,central,source,idk in [('tag',[z for z in T if z['department_scope']==d],x['tags'],'tag_id'),('collection',[z for z in CL['collections'] if z['department_scope']==d],x['collections'],'collection_id')]:
  assert len(central)==len(source),(d,typ)
  for i,(a,b) in enumerate(zip(central,source)):
   lb=labels(b); cols=('label_ar','label_am','label_en') if typ=='tag' else ('ar','am','en'); old=tuple(a.get(k,'') for k in cols)
   for k,l in zip(cols,['ar','am','en']):
    if lb[l]:a[k]=lb[l]
   if not a.get('canonical_key') or re.fullmatch(r'(tag|col)_\d+',a['canonical_key']):a['canonical_key']=key(lb['en']) or a['canonical_key']
   a['am_status']='needs_native_review';a['status']='PROPOSED';a['source_record']=f'audit/agents/phase1_subagent_outputs/{d}.json#/{typ}s/{i}'
   if typ=='tag':a['assignment_rule']=s(first(b,'assignment_rule','assignment_condition','rule','rule_criteria')) or a.get('assignment_rule','')
   else:
    a['mode']=s(first(b,'mode','type')) or a.get('mode',''); a['rule_expression']=s(first(b,'rule_expression','inclusion_rule','rule_criteria','rule','criteria','selection_rule')) or a.get('rule_expression','');a['exclusion_rule']=s(first(b,'exclusion_rule','exclusions'));a['governance_note']=s(first(b,'governance','notes','governance_rules'))
   a['activation_status']='REVIEW_REQUIRED';a['automation_status']='NOT_COMPILED'
   if typ=='tag' and a[idk]=='TAG-0009':
    a.update(label_ar='طاقة البطارية حتى 100 واط-ساعة — تحقق النقل مطلوب',label_en='Battery energy up to 100 Wh — transport review required',label_am='የባትሪ ኃይል እስከ 100 Wh — የመጓጓዣ ግምገማ ያስፈልጋል',assignment_rule='Candidate factual energy threshold only; never promise airline approval; evaluate carrier, battery type, packaging, and condition.');a['canonical_key']='battery_energy_up_to_100wh_review'
   if b.get(idk):aliases.append({'kind':typ,'department_id':d,'legacy_local_id':b[idk],'central_id':a[idk]})
   restor.append({'kind':typ,'id':a[idk],'department_id':d,'old_empty':str(not any(old)).lower(),'restored_labels':str(all(a.get(k) for k in cols)).lower(),'source':a['source_record']})
wr('tags.csv',T);jw(C/'collections.json',CL);wr('restored_labels.csv',restor,base=A)
# Correct approved filter applicability using canonical ID and dept; old generator classified all preceding dept facets as general.
F=rd('filter_definitions.csv'); fi={x['filter_id']:x for x in F}; fa=[]; fspec={d:[x for x in F if x['filter_id'].startswith('FLT-'+d+'-')] for d in di}; general=[x for x in F if x['filter_id'].startswith('FLT-GEN-')];
terms={'التخزين':('Storage','የማከማቻ አቅም'),'RAM':('RAM','ራም'),'نظام التشغيل':('Operating System','ኦፕሬቲንግ ሲስተም'),'المعالج':('Processor','ፕሮሰሰር'),'كرت الشاشة':('Graphics Card','ግራፊክስ ካርድ'),'النوع':('Type','ዓይነት'),'الدقة':('Resolution','ጥራት'),'الحجم':('Size','መጠን'),'الاتصال':('Connectivity','ግንኙነት'),'السعة':('Capacity','አቅም'),'القدرة':('Power','ኃይል'),'الجنس':('Gender','ጾታ'),'المقاس':('Size','መጠን'),'اللون':('Color','ቀለም'),'الخامة':('Material','ቁሳቁስ'),'الأبعاد':('Dimensions','ልኬቶች'),'الاستخدام':('Use','አጠቃቀም'),'ماركة السيارة':('Vehicle Make','የመኪና ብራንድ'),'الموديل':('Vehicle Model','የመኪና ሞዴል'),'سنة الصنع':('Model Year','የሞዴል ዓመት'),'نوع الرياضة':('Sport Type','የስፖርት ዓይነት'),'العمر المناسب':('Suitable Age','ተስማሚ ዕድሜ'),'العمر':('Age','ዕድሜ'),'المجال':('Field / Genre','ዘርፍ'),'اللغة':('Language','ቋንቋ'),'المؤلف':('Author','ደራሲ'),'المقاس حسب النوع':('Size by Type','መጠን በዓይነት'),'مصدر الطاقة':('Power Source','የኃይል ምንጭ'),'المناسبة':('Occasion','በዓል / አጋጣሚ'),'المستفيد':('Recipient','ተቀባይ')}
for f in F:
 if f['filter_scope']=='specialized':f['label_en'],f['label_am']=terms[f['label_ar']]
 f['am_status']='needs_native_review'
for d in di:
 for f in general+fspec[d]:fa.append({'filter_id':f['filter_id'],'department_id':d,'scope_rule':'ALL' if f in general else 'PRODUCT_TYPE_DYNAMIC','label_ar':f['label_ar'],'filter_scope':f['filter_scope'],'is_approved':'true','status':'APPROVED_BASELINE'})
wr('filter_definitions.csv',F);wr('filter_applicability.csv',fa)
# Explicit legacy filter alias per department, no generic color/material outside approved scopes.
filter_aliases={1:['STORAGE','RAM','OS'],2:['CPU','RAM','STORAGE','GPU'],3:['TYPE','RESOLUTION','SIZE','CONNECTIVITY'],4:['TYPE','CAPACITY','POWER'],5:['GENDER','SIZE','COLOR'],6:['GENDER','SIZE','COLOR'],7:['TYPE','SIZE','COLOR'],8:['TYPE','GENDER','MATERIAL'],9:['TYPE','COLOR','MATERIAL'],10:['MATERIAL','DIMENSIONS','COLOR'],11:['SIZE','COLOR','MATERIAL'],12:['TYPE','MATERIAL','CAPACITY'],13:['TYPE','POWER','USAGE'],14:['MAKE','MODEL','YEAR'],15:['SPORT-TYPE','SIZE','USAGE'],16:['TYPE','AGE'],17:['TYPE','AGE','SIZE'],18:['FIELD','LANGUAGE','AUTHOR','SIZE-BY-TYPE'],19:['TYPE','USAGE','POWER'],20:['OCCASION','RECIPIENT','TYPE']}
fdmap={d:dict(zip(filter_aliases[int(d[-2:])],[x['filter_id'] for x in fspec[d]])) for d in di}
flog=[]
def filt(d,ref):
 ref=s(ref); upper=ref.upper(); mp=fdmap[d]
 if not ref:return ''
 if ref in ('FLT-GEN-BRAND','FLT-GEN-02'):return 'FLT-GEN-02'
 if ref in ('FLT-GEN-CONDITION','FLT-GEN-05'):return 'FLT-GEN-05'
 if ref in fi and (ref.startswith('FLT-GEN-') or ref.startswith('FLT-'+d+'-')):return ref
 # Arabic labels exact by department; longest aliases first
 for f in fspec[d]:
  if f['label_ar'] in ref and f['label_ar']!='RAM':return f['filter_id']
 for k in sorted(mp,key=len,reverse=True):
  if re.search(r'(?<![A-Z])'+re.escape(k)+r'(?![A-Z])',upper):return mp[k]
 flog.append({'department_id':d,'legacy_ref':ref,'resolution':'NO_APPROVED_FACET'});return ''
# Units: normalize aliases; units describe dimensions, not exhaustive allowed ranges.
U=rd('measurement_units.csv'); uids={u['unit_id']:u for u in U}; unit_spec={
 'GB':('UOM-001','digital_storage',10**9),'GiB':('UOM-002','digital_storage',2**30),'W':('UOM-003','power',1),'Wh':('UOM-004','energy',3600),'mAh':('UOM-005','charge',3.6),'V':('UOM-006','voltage',1),'Hz':('UOM-007','frequency',1),'cm':('UOM-008','length',0.01),'mm':('UOM-009','length',0.001),'in':('UOM-010','length',0.0254),'kg':('UOM-011','mass',1),'g':('UOM-012','mass',0.001),'L':('UOM-013','volume',0.001),'BTU/h':('UOM-014','thermal_power',0.29307107),'RPM':('UOM-015','rotational_speed',1/60),
 'm':('UOM-016','length',1),'MP':('UOM-017','image_resolution',10**6),'px':('UOM-018','pixel_count',1),'Mbps':('UOM-019','data_rate',10**6),'lm':('UOM-020','luminous_flux',1),'g/m2':('UOM-021','areal_density',0.001),'kWh/year':('UOM-022','annual_energy',1),'dBA':('UOM-023','acoustic_level',None),'A':('UOM-024','current',1),'ct':('UOM-025','mass',0.0002),'TC':('UOM-026','thread_count',None),'count':('UOM-027','count',1),'person':('UOM-028','person_count',1),'year':('UOM-029','calendar_year',None),'%':('UOM-030','ratio',0.01),'hp':('UOM-031','mechanical_power',745.699872),'mL':('UOM-032','volume',1e-6),'month':('UOM-033','age_month',1),'min':('UOM-034','duration',60),'h':('UOM-035','duration',3600),'N·m':('UOM-036','torque',1),'°C':('UOM-037','temperature',None),'place setting':('UOM-038','place_setting_count',1),'atm':('UOM-039','pressure',101325),'cup':('UOM-040','cup_count',1),'tier':('UOM-041','tier_count',1),'bottle':('UOM-042','bottle_count',1),'position':('UOM-043','position_count',1)}
unit_alias={'UNIT-CM':'cm','UNIT-MM':'mm','UNIT-KG':'kg','UNIT-G':'g','UNIT-INCH':'in','UNIT-GB':'GB','UNIT-W':'W','UNIT-WH':'Wh','UNIT-V':'V','UNIT-HZ':'Hz','UNIT-L':'L','UNIT-BTU-H':'BTU/h','UNIT-RPM':'RPM','UNIT-GSM':'g/m2','UNIT-PLACE-SETTINGS':'place setting','UNIT-KWH-YR':'kWh/year','UNIT-DBA':'dBA','UNIT-A':'A','UNIT-CT':'ct','UNIT-PERSON':'person','UNIT-YEAR':'year','UNIT-PERCENT':'%','UNIT-HP':'hp','UNIT-ML':'mL','UNIT-MONTH':'month','UNIT-MIN':'min','UNIT-PIECE':'count','UNIT-PCS':'count','UNIT-COUNT':'count','UNIT-CUPS':'cup','UNIT-HR':'h','UNIT-TIERS':'tier','UNIT-PX':'px','UNIT-MBPS':'Mbps','UNIT-CELSIUS':'°C','pieces':'count','pcs':'count','bottles':'bottle','positions':'position','ANSI lm':'lm','rpm':'RPM','ml':'mL','Nm':'N·m'}
for sym,(id,dim,factor) in unit_spec.items():
 if id not in uids:row={'unit_id':id,'canonical_key':key(sym)+'_'+dim,'symbol':sym,'label_ar':sym,'dimension':dim,'precision_and_rule':'Explicit unit; do not mix dimensions','status':'PROPOSED'};U.append(row);uids[id]=row
 uids[id].update(dimension_key=dim,si_factor='' if factor is None else str(factor))
wr('measurement_units.csv',U);unit_review=[]
def unit(v,aid):
 v=s(v); sym=unit_alias.get(v,v)
 if sym in unit_spec:return unit_spec[sym][0]
 if v in uids:return v
 if v:unit_review.append({'attribute_id':aid,'raw_unit':v,'resolution':'REQUIRES_STRUCTURED_OR_CONTEXT_UNIT','active_unit_id':''})
 return ''
# Reconstruct actual raw attributes, including source-scope semantics. Do not collapse rows lacking canonical_key to 'attr'.
old_attrs=rd('attribute_definitions.csv'); old_by_id={x['attribute_id']:x for x in old_attrs}; old_by_key={x['canonical_key']:x for x in old_attrs}; old_by_label=collections.defaultdict(list)
for x in old_attrs:old_by_label[norm(x['label_en'])].append(x)
old_rel=rd('resolved_type_attributes.csv'); orig_depts=collections.defaultdict(set)
for x in old_rel:orig_depts[x['attribute_id']].add(pi[x['product_type_id']]['department_id'])
attrs={x['attribute_id']:dict(x) for x in old_attrs}; used={f'ATTR-{i:04}' for i in range(1,8)}; rawmap=[]; scope_review=[]; bind={}; next_id=max(int(x['attribute_id'].split('-')[1]) for x in old_attrs)+1; lookup_key={x['canonical_key']:x['attribute_id'] for x in old_attrs}; rawids={}; attr_sources=collections.defaultdict(list)
# Read source refs per department, map exact source URL to existing registry when possible.
sources=rd('source_registry.csv',R/'research'); srcbyurl=collections.defaultdict(list)
for x in sources:srcbyurl[x['url'].rstrip('/')].append(x['source_id'])
rawsrc={}
for d,x in raw.items():
 for i,b in enumerate(x['sources']):
  v=first(b,'source_id','id') or f'RAW-{i+1}';refs=srcbyurl.get(s(b.get('url')).rstrip('/'),[]);rawsrc[(d,v)]=refs
# Shared core, narrow references and allow unbranded as explicit candidate rather than forced arbitrary brand.
for a in old_attrs[:7]:
 for p in PT:
  d=p['department_id']; f=filt(d,a['approved_filter_ref']) if a['attribute_id'] in ('ATTR-0001','ATTR-0002','ATTR-0003','ATTR-0004') else ''
  bind[(a['attribute_id'],p['product_type_id'])]={'attribute_id':a['attribute_id'],'target_scope':p['product_type_id'],'rule_scope':'shared_core_resolved','requiredness_override':a['requiredness'],'required_if_override':a['required_if'],'applicability_if_override':a['applicability_if'],'approved_filter_ref_override':f,'status':'PROPOSED','scope_evidence':'baseline core; context dependent' if a['requiredness']=='conditional' else 'baseline core','scope_review':'true' if a['requiredness']=='conditional' else 'false'}
attrs['ATTR-0001']['requiredness']='conditional'; attrs['ATTR-0001']['required_if']='Brand known or applicable; allow unbranded/artisan without invented brand';
for p in PT:bind[('ATTR-0001',p['product_type_id'])].update(requiredness_override='conditional',required_if_override=attrs['ATTR-0001']['required_if'])
for id in list(used):attrs[id]['approved_filter_ref']= 'FLT-GEN-02' if id=='ATTR-0001' else 'FLT-GEN-05' if id=='ATTR-0002' else ''
for d,x in raw.items():
 pset={p['product_type_id'] for p in ptd[d]}
 for ix,b in enumerate(x['attributes']):
  lb=labels(b); k=s(b.get('canonical_key')) or key(lb['en']) or f'{d.lower()}_attribute_{ix+1}'; local_id=s(b.get('attribute_id')) or k
  candidates=[]
  if k in old_by_key:candidates.append(old_by_key[k])
  candidates+=old_by_label.get(norm(lb['en']),[])
  if d=='CAT-02' and ix==0:candidates.insert(0,old_by_id['ATTR-0041'])
  # Same label and known canonical key or unique dept provenance; never identify unrelated by fallback key.
  old=None
  for c in candidates:
   same=norm(c['label_en'])==norm(lb['en'])
   if (same and (c['canonical_key']==k or d in orig_depts[c['attribute_id']])) or (c['attribute_id'] in used and c['canonical_key']==k and same):
    old=c;break
  # common source terms color/material can share core even when local labels differ only when data meaning matches
  if old:aid=old['attribute_id']
  else:
   aid=f'ATTR-{next_id:04}';next_id+=1
  if aid not in used or aid not in attrs:
   row=dict(old_by_id.get(aid,{})); canonical=k
   if canonical in lookup_key and lookup_key[canonical]!=aid:canonical=d.lower().replace('-','_')+'_'+canonical
   while canonical in lookup_key and lookup_key[canonical]!=aid:canonical+='_'+str(ix+1)
   if aid=='ATTR-0041':canonical='processor_cpu'
   lookup_key[canonical]=aid
   dt=s(b.get('data_type')) or row.get('data_type','string'); dt={'enum/reference':'enum_reference','multi-reference':'multi_reference','enum':'enum_open'}.get(dt,dt)
   uv=first(b,'unit_id','unit_key','unit');uid=unit(uv,aid)
   val=first(b,'definition','definition_ar','notes') or row.get('definition') or lb['en']
   rawrefs=b.get('source_ids') or [];rawrefs=[rawrefs] if isinstance(rawrefs,str) else rawrefs
   sr=sorted({ref for rid in rawrefs for ref in rawsrc.get((d,rid),[])})
   row.update(attribute_id=aid,canonical_key=canonical,group=s(b.get('group')) or row.get('group') or 'specialized',label_ar=lb['ar'],label_am=lb['am'],label_en=lb['en'],definition=s(val),data_type=dt,unit_id=uid,allowed_unit_dimension=uids[uid]['dimension_key'] if uid else s(b.get('allowed_unit_dimension')) or 'contextual_or_none',cardinality=s(b.get('cardinality')) or ('multiple' if dt=='multi_reference' else 'single'),repeatable='true' if dt=='multi_reference' or s(b.get('cardinality')) in ('multi','multiple') or b.get('repeatable') is True else 'false',requiredness=s(b.get('requiredness')) or 'conditional',required_if=s(b.get('required_if')),applicability_if=s(b.get('applicability_if')),min_max_precision_if_supported=s(first(b,'min_max_precision_if_supported','min_max_supported')),value_mode=s(b.get('value_mode')) or ('dynamic_open' if dt in ('enum_reference','enum_or_reference','enum_open','multi_reference') else 'typed_dynamic'),dictionary_ref=s(b.get('dictionary_ref')),example_values=s(b.get('example_values')),validation_rule_id='VR3-TYPED',layer=s(b.get('layer')) or 'master',is_variant_candidate=s(b.get('is_variant_candidate')) or 'false',is_searchable=s(b.get('is_searchable')) or 'false',approved_filter_ref='',source_ids=';'.join(sr),status='PROPOSED')
   # base-only references were incorrectly applied to all 388 original rows
   attrs[aid]=row;used.add(aid)
  attr_sources[aid].append(f'{d}#{ix}')
  rawmap.append({'department_id':d,'raw_attribute_id':local_id,'raw_index':ix,'raw_label_en':lb['en'],'central_attribute_id':aid,'central_key':attrs[aid]['canonical_key'],'old_id_reused':str(aid in old_by_id).lower(),'source_path':f'audit/agents/phase1_subagent_outputs/{d}.json#/attributes/{ix}'})
  rawids[(d,local_id)]=aid
  scope=first(b,'product_type_id','applicable_product_types','applies_to_pt_keys'); explicit=scope is not None; reason='explicit_scope'; uncertain=False
  if isinstance(scope,str):scope=[scope]
  if scope:
   if any(str(v).startswith('ALL_') for v in scope): targets=pset
   else:
    targets={pkeys[d].get(str(v),str(v)) for v in scope}; invalid=targets-pset;targets &= pset
    if invalid:uncertain=True;scope_review.append({'department_id':d,'attribute_id':aid,'raw_id':local_id,'reason':'unresolved_explicit_scope_tokens','details':s(sorted(invalid))})
  else:
   cond=s(first(b,'applicability_if','required_if')); targets=set(re.findall(r'PT-\d{2}-\d{6}',cond))&pset
   # only use explicit positive membership condition when its scope is unambiguous
   if targets and ' in [' in cond and not re.search(r'\bor\b|not in|\.\.|NOT_APPLICABLE',cond,re.I):reason='positive_membership_condition'
   else:targets=pset;reason='department_candidate_scope_no_explicit_type_list';uncertain=True
  if not targets:scope_review.append({'department_id':d,'attribute_id':aid,'raw_id':local_id,'reason':'no_resolved_target','details':s(scope)});continue
  if uncertain:scope_review.append({'department_id':d,'attribute_id':aid,'raw_id':local_id,'reason':reason,'details':s(first(b,'required_if','applicability_if'))})
  f=filt(d,b.get('approved_filter_ref'))
  for pt in sorted(targets):
   r=s(b.get('requiredness')) or 'conditional'; r=r if r in ('required','optional','conditional') else 'conditional'
   if uncertain or (not b.get('requiredness')) or (r=='required' and b.get('required_if')):r='conditional'
   br={'attribute_id':aid,'target_scope':pt,'rule_scope':'pt_specific','requiredness_override':r,'required_if_override':s(b.get('required_if')) or ('Check applicability using source and type before publishing' if uncertain else ''),'applicability_if_override':s(b.get('applicability_if')),'approved_filter_ref_override':f,'status':'PROPOSED','scope_evidence':reason,'scope_review':str(uncertain or not b.get('requiredness')).lower()}
   if (aid,pt) in bind and bind[(aid,pt)]['rule_scope']!='shared_core_resolved':
    # Explicitly report duplicated semantic definitions rather than overwrite.
    scope_review.append({'department_id':d,'attribute_id':aid,'raw_id':local_id,'reason':'multiple_source_bindings_same_pair','details':pt})
   bind[(aid,pt)]=br
# All prior attribute IDs retained; unreferenced definitions clearly historical and excluded from active binding.
active={k[0] for k in bind}; retired=[]
for aid,a in attrs.items():
 if aid not in active:a['status']='RETAINED_UNBOUND_REVIEW';retired.append({'attribute_id':aid,'reason':'No reconstructed source binding; preserved, not enabled'})
 if aid in active and aid not in {f'ATTR-{i:04}' for i in range(1,8)}:a['validation_rule_id']='VR3-TYPED'
 if a.get('unit_id') and a['unit_id'] not in uids:a['unit_id']=unit(a['unit_id'],aid)
 if a.get('data_type')=='measurement' and not a.get('unit_id'):unit_review.append({'attribute_id':aid,'raw_unit':'','resolution':'EXPLICIT_UNIT_REQUIRED_AT_ENTRY; applicability review','active_unit_id':''})
 a['source_raw_records']=';'.join(attr_sources[aid]); a['am_status']='needs_native_review'
 if a['attribute_id']=='ATTR-0041':a['canonical_key']='processor_cpu';a['validation_rule_id']='VR-0016'
# canonical dictionary references not invented: register open schemes and distinguish controlled dictionaries.
registry=[]
for ref in sorted({x['dictionary_ref'] for x in attrs.values() if x.get('dictionary_ref')}):
 p=C/ref;registry.append({'dictionary_ref':ref,'mode':'CONTROLLED_FILE' if p.is_file() else 'DYNAMIC_REFERENCE_SCHEME_REVIEW','file':str(p.relative_to(R)) if p.is_file() else '', 'rule':'Review new central terms; actual factual values remain dynamic; no fixed enumeration' if not p.is_file() else 'Validate by stable ID; new central terms require approval','status':'PROPOSED'})
wr('dictionary_registry.csv',registry);wr('attribute_definitions.csv',list(attrs.values()));wr('attribute_source_aliases.csv',rawmap,base=A);wr('attribute_scope_review.csv',scope_review,base=A);wr('unbound_attributes.csv',retired,['attribute_id','reason'],base=A);wr('unit_review.csv',unit_review,['attribute_id','raw_unit','resolution','active_unit_id'],base=A);wr('legacy_filter_review.csv',flog,['department_id','legacy_ref','resolution'],base=A)
# resolved relation includes binding-specific rules, never reuses unrelated records.
B=sorted(bind.values(),key=lambda x:(x['target_scope'],x['attribute_id']));wr('type_attribute_map.csv',B)
resolved=[]
for b in B:
 a=attrs[b['attribute_id']];row={k:v for k,v in a.items() if k not in ['canonical_key']};row['product_type_id']=b['target_scope'];row['requiredness']=b['requiredness_override'];row['required_if']=b['required_if_override'];row['applicability_if']=b['applicability_if_override'];row['approved_filter_ref']=b['approved_filter_ref_override'];row['scope_evidence']=b['scope_evidence'];row['scope_review']=b['scope_review'];resolved.append(row)
wr('resolved_type_attributes.csv',resolved)
# Replace stale attribute value examples with recovered raw-derived per attribute/dept examples.
values=[]; seen=set()
for m in rawmap:
 k=(m['central_attribute_id'],m['department_id']);
 if k in seen:continue
 seen.add(k);a=attrs[k[0]];b=raw[m['department_id']]['attributes'][m['raw_index']];v=s(b.get('example_values'))
 if v:values.append({'attribute_id':k[0],'canonical_key':a['canonical_key'],'department_id':k[1],'example_values':v,'status':'PROPOSED_SOURCE_EXAMPLES_NOT_CLOSED_ENUM','source_record':m['source_path']})
wr('attribute_value_examples.csv',values)
# Keywords: preserve legacy records, add canonical multilingual label for all nodes. Existing invalid scopes quarantined.
KW=rd('keywords.csv'); kn=max(int(x['keyword_id'].split('-')[1]) for x in KW)+1; direct={x['scope_id'] for x in KW if x['scope_id'] in nodes}; kwset={(x['scope_id'],norm(x['term_en'])) for x in KW}
for x in KW:
 x['activation_status']='REVIEW_REQUIRED' if x['scope_id'] not in nodes or nodes[x['scope_id']]['department_id']!=x['department_id'] else 'LEXICAL_CANDIDATE';x['source_record']='phase2 historical lexical record'
for id,n in nodes.items():
 if (id,norm(n['label_en'])) in kwset:continue
 KW.append({'keyword_id':f'KW-{kn:06}','department_id':n['department_id'],'scope_id':id,'term_ar':n['label_ar'],'term_am':n['label_am'],'term_en':n['label_en'],'am_status':'needs_native_review','status':'PROPOSED','activation_status':'CANONICAL_LABEL_CANDIDATE','source_record':'common taxonomy canonical labels'});kn+=1
wr('keywords.csv',KW)
# Legacy synonyms are suggestions, not production expansion. Canonical scoped aliases safe by construction. Preserve all prior IDs.
S=rd('synonyms.csv');sn=max(int(x['synonym_id'].split('-')[1]) for x in S)+1
for x in S:
 x['anti_overexpansion_rule']='Never expand automatically before individual equivalence review; match exact scope and exact normalized whole phrase; no sibling types, no transitive closure. '+x.get('anti_overexpansion_rule','');x['activation_status']='HOLD_EQUIVALENCE_REVIEW';x['source_record']='phase2 historical candidate'
for p in PT:
 id=p['product_type_id'];S.append({'synonym_id':f'SYN-{sn:04}','department_scope':p['department_id'],'canonical_term':p['canonical_key'],'variants_ar':p['label_ar'],'variants_am':p['label_am'],'variants_en':p['label_en'],'context_scope':id,'anti_overexpansion_rule':'Exact full canonical label only in this type; no substring, no transitivity, no expansion to siblings; Amharic pending native review.','status':'PROPOSED','activation_status':'CANONICAL_LABEL_ONLY','source_record':'common/product_types.csv'});sn+=1
wr('synonyms.csv',S)
# External taxonomy: no placeholders accepted as verified. Targeted independent evidence from Google public taxonomy 2021-09-21.
EX=rd('external_taxonomy_mappings.csv'); verified_map={
 'PT-01-000001':('267','Electronics > Communications > Telephony > Mobile Phones','broader',1410),'PT-01-000002':('267','Electronics > Communications > Telephony > Mobile Phones','broader',1410),'PT-01-000003':('267','Electronics > Communications > Telephony > Mobile Phones','broader',1410),'PT-01-000004':('4745','Electronics > Computers > Tablet Computers','exact',1437),'PT-01-000005':('3539','Electronics > Computers > Handheld Devices > E-Book Readers','exact',1432),'PT-01-000006':('505295','Electronics > Electronics Accessories > Power > Power Adapters & Chargers','broader',1596),'PT-01-000007':('505295','Electronics > Electronics Accessories > Power > Power Adapters & Chargers','broader',1596),'PT-01-000008':('505295','Electronics > Electronics Accessories > Power > Power Adapters & Chargers','broader',1596),'PT-01-000011':('2353','Electronics > Communications > Telephony > Mobile Phone Accessories > Mobile Phone Cases','exact',1402),'PT-01-000016':('5308','Electronics > Electronics Accessories > Computer Accessories > Stylus Pens','broader',1486),'PT-01-000019':('7347','Electronics > Communications > Telephony > Mobile Phone Accessories > Mobile Phone Replacement Parts','broader',1407),'PT-01-000021':('7347','Electronics > Communications > Telephony > Mobile Phone Accessories > Mobile Phone Replacement Parts','broader',1407),'PT-02-000001':('328','Electronics > Computers > Laptops','broader',1435),'PT-02-000002':('328','Electronics > Computers > Laptops','broader',1435),'PT-02-000003':('325','Electronics > Computers > Desktop Computers','broader',1429),'PT-02-000004':('325','Electronics > Computers > Desktop Computers','broader',1429),'PT-02-000008':('292','Electronics > Electronics Accessories > Computer Components > Computer Processors','broader',1492),'PT-02-000009':('297','Electronics > Electronics Accessories > Computer Components > I/O Cards & Adapters > Video Cards & Adapters','broader',1504),'PT-02-000012':('291','Electronics > Electronics Accessories > Computer Components > Computer Power Supplies','exact',1491)}
seen=set()
for e in EX:
 e['phase2_external_id']=e['external_id'];e['phase2_external_path']=e['external_path'];e['phase2_version']=e['version'];e['external_system']={'Google':'Google Product Taxonomy','Shopify':'Shopify Product Taxonomy','Shopify Standard Product Taxonomy':'Shopify Product Taxonomy','GS1_GPC':'GS1 GPC'}.get(e['external_system'],e['external_system']);e['verification_status']='NEEDS_INDEPENDENT_VERIFICATION';e['source_url']='';e['source_locator']='';e['export_allowed']='false'
 if e['external_id']=='UNSPECIFIED_IN_SOURCE':e['external_id']=''
 if e['external_path']=='SEE_RATIONALE_OR_EXTERNAL_ID':e['external_path']=''
 if e['external_system']=='Google Product Taxonomy' and e['internal_id'] in verified_map and e['internal_id'] not in seen:
  v=verified_map[e['internal_id']];seen.add(e['internal_id']);e.update(external_id=v[0],external_path=v[1],version='2021-09-21',match_type=v[2],verification_status='DIRECT_SOURCE_CODE_PATH_CHECKED_PROPOSED_MAPPING',source_url='https://www.google.com/basepages/producttype/taxonomy-with-ids.en-US.txt',source_locator=f'line {v[3]}',export_allowed='false',rationale='Code and path verified from official taxonomy; match relation is a proposed design decision; not approved for export.')
for pid,v in verified_map.items():
 if pid not in seen:EX.append({'internal_id':pid,'entity_level':'product_type','external_system':'Google Product Taxonomy','version':'2021-09-21','external_id':v[0],'external_path':v[1],'match_type':v[2],'rationale':'Official code/path; proposed mapping, review before export','verification_status':'DIRECT_SOURCE_CODE_PATH_CHECKED_PROPOSED_MAPPING','source_url':'https://www.google.com/basepages/producttype/taxonomy-with-ids.en-US.txt','source_locator':f'line {v[3]}','export_allowed':'false'})
wr('external_taxonomy_mappings.csv',EX)
# Restore missing manufacturer/model observations from source records, NOT official model verification.
brands=rd('brands.csv'); M=rd('manufacturers.csv'); MD=rd('models.csv'); mcount=max(int(x['manufacturer_id'].split('-')[1]) for x in M)+1; mdlcount=max(int(x['model_id'].split('-')[1]) for x in MD)+1
mnames={norm(x['manufacturer_name']):x for x in M}; mnew=[]; mdnew=[]
for b in brands:
 name=b['manufacturer_if_known'];
 if name and norm(name) not in mnames and not any(v in name.lower() for v in ['cooperatives','ecosystem','regional']):
  row={'manufacturer_id':f'MFR-{mcount:04}','canonical_key':key(name),'manufacturer_name':name,'associated_brands':b['brand_name'],'applicable_departments':b['applicable_departments'],'status':'PROPOSED_NEEDS_MANUFACTURER_VERIFICATION'};M.append(row);mnames[norm(name)]=row;mnew.append(row);mcount+=1
modelkeys={(norm(x['brand']),norm(x['mpn_or_model_code'])) for x in MD}
for d,x in raw.items():
 for i,b in enumerate(x['brands_observed']):
  name=s(first(b,'brand','brand_name','name_en','name')); models=b.get('observed_models') or []
  if isinstance(models,str):models=[models]
  for model in models:
   model=s(model)
   if not name or not model or (norm(name),norm(model)) in modelkeys:continue
   row={'model_id':f'MDL-{mdlcount:06}','canonical_key':key(name+' '+model),'brand':name,'manufacturer':'','product_family':model,'mpn_or_model_code':'','regional_edition':'','department_id':d,'status':'OBSERVED_MODEL_FAMILY_NEEDS_VERIFICATION','source_record':f'audit/agents/phase1_subagent_outputs/{d}.json#/brands_observed/{i}','observed_model_text':model};MD.append(row);mdnew.append(row);modelkeys.add((norm(name),norm(model)));mdlcount+=1
wr('manufacturers.csv',M);wr('models.csv',MD);wr('manufacturer_model_coverage.csv',[{'department_id':d,'brand_count':sum(d in x['applicable_departments'].split(';') for x in brands),'manufacturer_count':sum(d in x['applicable_departments'].split(';') for x in M),'model_count':sum(x['department_id']==d for x in MD),'coverage_status':'PARTIAL_OR_NOT_APPLICABLE_PER_PRODUCT','note':'Do not invent manufacturer/model for artisan/generic products; verify legal manufacturer and precise MPN separately.'} for d in di],base=A)
# Translation synchronization for all canonical names, including filter labels; no falsely certified Amharic.
TR=rd('translations.csv');tix={(x['entity_type'],x['entity_id']):x for x in TR};tn=max(int(x['translation_id'].split('-')[1]) for x in TR)+1
trdata=[]
for typ,rows,idk,fields in [('department',D,'department_id',('label_ar','label_am','label_en')),('category',CAT,'category_id',('label_ar','label_am','label_en')),('product_type',PT,'product_type_id',('label_ar','label_am','label_en')),('attribute',list(attrs.values()),'attribute_id',('label_ar','label_am','label_en')),('tag',T,'tag_id',('label_ar','label_am','label_en')),('collection',CL['collections'],'collection_id',('ar','am','en')),('keyword',KW,'keyword_id',('term_ar','term_am','term_en')),('color',rd('colors.csv'),'color_id',('label_ar','label_am','label_en')),('material',rd('materials.csv'),'material_id',('label_ar','label_am','label_en')),('filter',F,'filter_id',('label_ar','label_am','label_en')),('condition',rd('conditions.csv'),'condition_id',('label_ar','label_am','label_en')),('country',rd('countries.csv'),'country_id',('label_ar','label_am','label_en')),('selling_unit',rd('selling_units.csv'),'selling_unit_id',('label_ar','label_am','label_en'))]:
 for x in rows:
  id=x[idk];y=tix.get((typ,id));
  if not y:y={'translation_id':f'TR-{tn:05}','entity_id':id,'entity_type':typ};tn+=1;TR.append(y);tix[(typ,id)]=y
  for l,k in zip(['ar','am','en'],fields):y[l]=x.get(k,'')
  y['am_status']='needs_native_review';y['source_record']='canonical dictionary '+typ
wr('translations.csv',TR);wr('translations_missing.csv',[x for x in TR if not all(x.get(k,'').strip() for k in ['ar','am','en'])],list(TR[0]),base=A)
wr('unverified_translations.csv',[{'translation_id':x['translation_id'],'entity_id':x['entity_id'],'entity_type':x['entity_type'],'am':x['am'],'status':'needs_native_review'} for x in TR],base=R/'qa')
# Scope-specific datasets synchronized; add Phase III override notice to per-dept documentation, preserve original prose.
for d in di:
 folder=R/'departments'/d; pp={p['product_type_id'] for p in ptd[d]};rr=[x for x in resolved if x['product_type_id'] in pp];wr('03_ATTRIBUTE_MATRIX.csv',rr,base=folder)
 append_md(folder/'00_SPECIFICATION_AR.md',f'## ملحق تصحيح المرحلة الثالثة — {d}\nالمصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` ({len(rr)} علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.')
 append_md(folder/'07_SEARCH_FILTER_SORT.md','## ملحق المرحلة الثالثة\nالمرجع التنفيذي المقترح للفلاتر هو `common/filter_applicability.csv` و`common/resolved_type_attributes.csv`؛ لا فلاتر خاصة بقسم آخر، ولا فلاتر مستقبلية. لا تفعل أي مرادف تاريخي قبل تدقيق التكافؤ.')
 append_md(folder/'06_ORGANIZATION_AND_DISCOVERY.md','## ملحق المرحلة الثالثة\nتم استرجاع بيانات الوسوم والمجموعات من السجل الخام، وتوسعة الكلمات إلى جميع عقد الشجرة والأنواع. القواعد النصية لا تشغّل آليًا قبل التحويل والفحص والموافقة، والمرادفات التاريخية قيد مراجعة؛ لا توسعة عابرة للأنواع.')
# Registry of original IDs and aliases. Old identifiers remain resolvable.
wr('local_to_central_aliases.csv',aliases,base=A)
# Structured typed validation registry. Historical rules preserved; inaccurate raw IDs corrected, but unsupported complex semantics explicitly review.
V=jread(C/'validation_rules.json'); V['version']='phase3-prototype'; V['execution_note']='engine/catalog_engine.py implements typed validation and selected rule handlers; natural-language and regulatory assertions remain review gates, not eval.'
for v in V['rules']:
 old=v['applies_to_attributes'];v['phase2_applies_to_attributes']=old; new=[]
 for z in old:
  if z in attrs or z=='*':new.append(z)
  else:
   matches=[aid for (d,local),aid in rawids.items() if local==z];new.extend(matches)
 v['applies_to_attributes']=sorted(set(new));v['execution_status']='IMPLEMENTED_TYPED_OR_REFERENCE' if v['validation_rule_id'] in ['VR-0001','VR-0002','VR-0003','VR-0004','VR-0005','VR-0006','VR-0007','VR-0008','VR-0009','VR-0014','VR-0016'] else 'PARTIAL_OR_MANUAL_REVIEW'
V['rules'].append({'validation_rule_id':'VR3-TYPED','name':'Typed dynamic input validation','applies_to_attributes':sorted(active),'rule_type':'typed_contract','parameters':{'reject_non_finite':True,'explicit_measurement_unit':True,'no_eval':True},'execution_status':'IMPLEMENTED_TYPED_OR_REFERENCE','status':'PROPOSED','error_message_ar':'قيمة غير متوافقة مع عقد الخاصية أو تحتاج مراجعة','error_message_en':'Invalid typed value or review required'})
jw(C/'validation_rules.json',V)
# Rebuild filter binding coverage; every approved specialized facet either has actual source binding or explicit gap.
fb=[]
for d in di:
 for f in fspec[d]:
  rs=[x for x in resolved if x['approved_filter_ref']==f['filter_id'] and pi[x['product_type_id']]['department_id']==d];fb.append({'department_id':d,'filter_id':f['filter_id'],'label_ar':f['label_ar'],'binding_count':len(rs),'attribute_ids':';'.join(sorted({x['attribute_id'] for x in rs})),'status':'PROPOSED_BINDINGS_REVIEW' if rs else 'OPEN_NO_SOURCE_BINDING'})
wr('filter_binding_coverage.csv',fb,base=A)
# Explicit source-level evidence notes; carry original evidence registry unchanged, add independent bounded references.
newsrc=[('P3-SRC-001','Google Product Taxonomy, 2021-09-21','Google','https://www.google.com/basepages/producttype/taxonomy-with-ids.en-US.txt','2021-09-21','Lines 1400–1504, 1596; code/path verified for selected phone/computer types, not full list'),('P3-SRC-002','Product data specification','Google','https://support.google.com/merchants/answer/7052112','live page','Distinguishes identifiers, condition, color and size; does not approve Mutaz refurbished'),('P3-SRC-003','Item group ID','Google','https://support.google.com/merchants/answer/6324507?hl=en','live page','Variant grouping guidance; does not justify Cartesian creation'),('P3-SRC-004','GTIN structure','GS1','https://support.gs1.org/support/solutions/articles/43000734095-how-do-gs1-gtins-and-barcodes-work-','live page','Check digit is structural only; not proof of ownership or assignment'),('P3-SRC-005','Foreign Exchange Management directives','NBE','https://nbe.gov.et/directives/foreign-exchange-management/','FXD/05/2026 and preceding amendments','FXD/01/2024 is amended; cannot infer marketplace USD settlement permission'),('P3-SRC-006','FX FAQ','NBE','https://nbe.gov.et/fx/','live page','Review merchant foreign currency acceptance and bank approval; no live integration verified'),('P3-SRC-007','ECA services','ECA','https://www.eca.et/services/','live page','Equipment type approval exists; exact product obligations require review'),('P3-SRC-008','Trade license service','MoTRI','https://www.motri.gov.et/en/service_category/trade-license/view','live page','Business activity license required; exact merchant-document matrix still open'),('P3-SRC-009','Commercial registration','MoTRI','https://motri.gov.et/en/service_category/commercial-registration/view','live page','Registration service requirements; entity-specific review remains')]
wr('phase3_web_evidence.csv',[dict(zip(['source_id','title','publisher','url','version','verified_scope'],x),access_date='2026-12-01',status='DIRECT_SOURCE_REVIEW_LIMITED') for x in newsrc],base=R/'research')
# Synthetic master product brand/model coherence repair only; no real catalog instances.
masters=jread(R/'examples/master_products.json'); modelby={x['model_id']:x for x in MD};br_by={norm(x['brand_name']):x['brand_id'] for x in brands}; fix=[]
for m in masters:
 mdl=modelby.get(m.get('model_id')); bid=br_by.get(norm(mdl['brand'])) if mdl else None
 if bid and bid!=m['brand_id']:fix.append({'id':m['master_product_id'],'old_brand_id':m['brand_id'],'new_brand_id':bid,'reason':'align synthetic example with model brand'});m['brand_id']=bid
jw(R/'examples/master_products.json',masters);wr('synthetic_example_corrections.csv',fix,['id','old_brand_id','new_brand_id','reason'],base=A)
# Per-type review coverage
coverage=[]
for d in di:
 pp={p['product_type_id'] for p in ptd[d]};rs=[x for x in resolved if x['product_type_id'] in pp];coverage.append({'department_id':d,'types':len(pp),'categories':sum(x['department_id']==d for x in CAT),'raw_attribute_records':len(raw[d]['attributes']),'reconstructed_attribute_ids':len({x['attribute_id'] for x in rs}),'bindings':len(rs),'scope_review_bindings':sum(x['scope_review']=='true' for x in rs),'keyword_count':sum(x['department_id']==d for x in KW),'types_with_direct_keywords':len(pp&{x['scope_id'] for x in KW}),'legacy_synonyms_held':sum(x['department_scope']==d and x['activation_status']=='HOLD_EQUIVALENCE_REVIEW' for x in S),'canonical_label_synonyms':sum(x['department_scope']==d and x['activation_status']=='CANONICAL_LABEL_ONLY' for x in S),'scope_hold_types':sum(x['department_id']==d and x['scope_status']=='HOLD_BOUNDARY_REVIEW' for x in flags)})
wr('department_coverage.csv',coverage,base=A)
counts={'phase2_files_verified':len(checks),'departments':len(D),'categories_l2':sum(x['level']=='2' for x in CAT),'categories_l3':sum(x['level']=='3' for x in CAT),'product_types':len(PT),'raw_attributes_recovered':len(rawmap),'attributes_total':len(attrs),'attributes_active_candidate':len(active),'attributes_unbound_preserved':len(retired),'new_attribute_ids':len(attrs)-len(old_attrs),'bindings':len(resolved),'bindings_needing_scope_review':sum(x['scope_review']=='true' for x in resolved),'filter_applicability_rows':len(fa),'specialized_filters_with_bindings':sum(int(x['binding_count'])>0 for x in fb),'specialized_filters_total':len(fb),'bad_filter_refs':sum(bool(x['approved_filter_ref']) and x['approved_filter_ref'] not in fi for x in resolved),'measurement_units':len(U),'unit_review_rows':len(unit_review),'keywords':len(KW),'types_with_keywords':len(set(pi)&{x['scope_id'] for x in KW}),'synonym_records':len(S),'legacy_synonyms_held':sum(x['activation_status']=='HOLD_EQUIVALENCE_REVIEW' for x in S),'canonical_synonyms':sum(x['activation_status']=='CANONICAL_LABEL_ONLY' for x in S),'translations':len(TR),'translations_missing_any':sum(not all(x.get(k,'').strip() for k in ['ar','am','en']) for x in TR),'tags':len(T),'tags_blank':sum(not all(x['label_'+l].strip() for l in ['ar','am','en']) for x in T),'collections':len(CL['collections']),'collections_blank':sum(not all(x[l].strip() for l in ['ar','am','en']) for x in CL['collections']),'external_mappings':len(EX),'external_code_path_checked':sum(x['verification_status'].startswith('DIRECT_SOURCE') for x in EX),'external_pending':sum(x['verification_status']=='NEEDS_INDEPENDENT_VERIFICATION' for x in EX),'manufacturers':len(M),'models':len(MD),'new_observed_models':len(mdnew),'boundary_holds':sum(x['scope_status']=='HOLD_BOUNDARY_REVIEW' for x in flags),'new_web_sources':len(newsrc)}
jw(A/'counts.json',counts);print(json.dumps(counts,indent=2))
