"""Integrity assertions on candidate data; passing does not confer semantic approval."""
from collections import Counter
from catalog_engine import Catalog, load

def check(c):
    d=c.data; out={}
    def test(name,flag,detail=''):out[name]={'passed':bool(flag),'detail':detail}
    def unique(table,key):return len({x[key] for x in d[table]})==len(d[table]) and all(x[key] for x in d[table])
    for table,key in [('departments','department_id'),('categories','category_id'),('product_types','product_type_id'),('attribute_definitions','attribute_id'),('measurement_units','unit_id'),('filter_definitions','filter_id'),('keywords','keyword_id'),('synonyms','synonym_id'),('translations','translation_id'),('brands','brand_id'),('manufacturers','manufacturer_id'),('models','model_id')]:test('unique_'+table,unique(table,key))
    deps={x['department_id'] for x in d['departments']};cats={x['category_id']:x for x in d['categories']};pt=c.pt
    test('20_departments',deps=={f'CAT-{i:02d}' for i in range(1,21)})
    test('taxonomy_levels_and_parents',all((x['level']=='2' and x['parent_id']==x['department_id'] and x['department_id'] in deps) or (x['level']=='3' and x['parent_id'] in cats and cats[x['parent_id']]['level']=='2' and cats[x['parent_id']]['department_id']==x['department_id']) for x in cats.values()))
    test('product_type_parent',all(x['parent_node_id'] in cats and cats[x['parent_node_id']]['department_id']==x['department_id'] for x in pt.values()))
    test('attribute_canonical_keys_unique',unique('attribute_definitions','canonical_key'))
    test('binding_pairs_unique',len(c.bind)==len(d['resolved_type_attributes']))
    test('binding_fk',all(p in pt and a in c.attr for p,a in c.bind))
    test('template_resolved_same_keys',{(x['target_scope'],x['attribute_id']) for x in d['type_attribute_map']}==set(c.bind) and len(d['type_attribute_map'])==len(c.bind))
    test('binding_scope_explicit',all(x['scope_review'] in ('true','false') and x['scope_evidence'] for x in c.bind.values()))
    test('units_fk',all(not x['unit_id'] or x['unit_id'] in c.units for x in [*c.attr.values(),*c.bind.values()]))
    test('unit_dimensions',all(not x['unit_id'] or x['allowed_unit_dimension'] in ('none','contextual_or_none','') or c.units.get(x['unit_id'],{}).get('dimension_key')==x['allowed_unit_dimension'] for x in [*c.attr.values(),*c.bind.values()]))
    test('rules_fk',all(x['validation_rule_id'] in c.rules for x in [*c.attr.values(),*c.bind.values()]))
    filters={x['filter_id'] for x in d['filter_definitions']}
    test('filter_scope_fk',all(a in deps and b in filters for a,b in c.filter_scope) and len(c.filter_scope)==len(d['filter_applicability']))
    test('binding_filter_scope',all(not x['approved_filter_ref'] or (pt[p]['department_id'],x['approved_filter_ref']) in c.filter_scope for (p,a),x in c.bind.items()))
    test('6_general_filters_per_department',all(sum(f.startswith('FLT-GEN-') for f in c.allowed_filters(dep))==6 for dep in deps))
    test('translation_nonblank',all(all(x[l].strip() for l in ('ar','am','en')) for x in d['translations']))
    test('translation_entity_unique',len({(x['entity_type'],x['entity_id']) for x in d['translations']})==len(d['translations']))
    test('am_not_claimed_verified',all(x['am_status']=='needs_native_review' for x in d['translations']))
    test('tag_labels_nonblank',all(all(x['label_'+l].strip() for l in ('ar','am','en')) for x in d['tags']))
    cl=load('common/collections.json',c.root)['collections'];test('collection_labels_nonblank',all(all(x[l].strip() for l in ('ar','am','en')) for x in cl))
    test('keyword_scope_fk',all(x['scope_id'] in deps|set(cats)|set(pt) and x['department_id'] in deps and (x['scope_id']==x['department_id'] or (cats.get(x['scope_id']) or pt.get(x['scope_id']) or {}).get('department_id')==x['department_id']) for x in d['keywords']))
    test('keywords_all_types',set(pt)<={x['scope_id'] for x in d['keywords']})
    test('synonym_guard',all(x['anti_overexpansion_rule'].strip() and x['activation_status'] in ('HOLD_EQUIVALENCE_REVIEW','CANONICAL_LABEL_ONLY','CURATED_LEXICAL_CANDIDATE') for x in d['synonyms']))
    test('no_external_unverified_export',all(x['export_allowed']=='false' for x in d['external_taxonomy_mappings']))
    test('external_verified_nonplaceholder',all(x['external_id'] and x['external_path'] and x['source_url'] and 'UNSPECIFIED' not in x['external_id'] and 'SEE_RATIONALE' not in x['external_path'] for x in d['external_taxonomy_mappings'] if x['verification_status'].startswith('DIRECT_SOURCE')))
    test('all_candidate_types_held_from_publication',set(c.scopes)==set(pt) and all(x['activation_allowed']=='false' for x in c.scopes.values()))
    return out
