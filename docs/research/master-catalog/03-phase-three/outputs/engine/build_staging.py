"""Portable SQLite staging for Phase III candidate review, not production design.
Usage: python engine/build_staging.py /tmp/mutaz_review.sqlite
"""
import csv,sqlite3,sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def data(n):
 with (ROOT/'common'/f'{n}.csv').open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def build(path):
 p=Path(path)
 if p.exists():raise FileExistsError('Refusing to overwrite '+str(p))
 con=sqlite3.connect(p);con.execute('PRAGMA foreign_keys=ON')
 try:
  con.executescript('''CREATE TABLE department(id TEXT PRIMARY KEY, payload TEXT NOT NULL);
CREATE TABLE category(id TEXT PRIMARY KEY, department_id TEXT NOT NULL REFERENCES department(id), parent_id TEXT REFERENCES category(id), level INTEGER NOT NULL CHECK(level IN (2,3)), payload TEXT NOT NULL, CHECK((level=2 AND parent_id IS NULL) OR (level=3 AND parent_id IS NOT NULL)));
CREATE TABLE product_type(id TEXT PRIMARY KEY, department_id TEXT NOT NULL REFERENCES department(id), parent_id TEXT NOT NULL REFERENCES category(id), activation_allowed INTEGER NOT NULL CHECK(activation_allowed=0), payload TEXT NOT NULL);
CREATE TABLE unit(id TEXT PRIMARY KEY, dimension TEXT NOT NULL, payload TEXT NOT NULL);
CREATE TABLE attribute(id TEXT PRIMARY KEY, canonical_key TEXT NOT NULL UNIQUE, unit_id TEXT REFERENCES unit(id), payload TEXT NOT NULL);
CREATE TABLE filter(id TEXT PRIMARY KEY, payload TEXT NOT NULL);
CREATE TABLE department_filter(department_id TEXT REFERENCES department(id), filter_id TEXT REFERENCES filter(id), PRIMARY KEY(department_id,filter_id));
CREATE TABLE binding(product_type_id TEXT REFERENCES product_type(id), attribute_id TEXT REFERENCES attribute(id), filter_id TEXT REFERENCES filter(id), scope_review INTEGER NOT NULL CHECK(scope_review IN(0,1)), payload TEXT NOT NULL, PRIMARY KEY(product_type_id,attribute_id));
CREATE TABLE keyword(id TEXT PRIMARY KEY, department_id TEXT REFERENCES department(id), scope_id TEXT NOT NULL, payload TEXT NOT NULL);
CREATE TABLE external_mapping(row_id INTEGER PRIMARY KEY, internal_id TEXT NOT NULL, external_system TEXT NOT NULL, verification_status TEXT NOT NULL, export_allowed INTEGER NOT NULL CHECK(export_allowed=0), payload TEXT NOT NULL);
CREATE TABLE translation(id TEXT PRIMARY KEY, entity_id TEXT NOT NULL, entity_type TEXT NOT NULL, ar TEXT NOT NULL CHECK(length(trim(ar))>0), am TEXT NOT NULL CHECK(length(trim(am))>0), en TEXT NOT NULL CHECK(length(trim(en))>0), review_status TEXT NOT NULL, UNIQUE(entity_id,entity_type));
CREATE TABLE reference_record(table_name TEXT NOT NULL, row_num INTEGER NOT NULL, payload TEXT NOT NULL, PRIMARY KEY(table_name,row_num));
CREATE VIEW explicit_scope_binding AS SELECT * FROM binding WHERE scope_review=0;
CREATE VIEW held_scope_binding AS SELECT * FROM binding WHERE scope_review=1;''')
  j=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True)
  con.executemany('INSERT INTO department VALUES(?,?)',[(x['department_id'],j(x)) for x in data('departments')])
  con.executemany('INSERT INTO category VALUES(?,?,?,?,?)',[(x['category_id'],x['department_id'],x['parent_id'] if x['level']=='3' else None,int(x['level']),j(x)) for x in sorted(data('categories'),key=lambda x:x['level'])])
  con.executemany('INSERT INTO product_type VALUES(?,?,?,?,?)',[(x['product_type_id'],x['department_id'],x['parent_node_id'],0,j(x)) for x in data('product_types')])
  con.executemany('INSERT INTO unit VALUES(?,?,?)',[(x['unit_id'],x['dimension_key'],j(x)) for x in data('measurement_units')])
  con.executemany('INSERT INTO attribute VALUES(?,?,?,?)',[(x['attribute_id'],x['canonical_key'],x['unit_id'] or None,j(x)) for x in data('attribute_definitions')])
  con.executemany('INSERT INTO filter VALUES(?,?)',[(x['filter_id'],j(x)) for x in data('filter_definitions')])
  con.executemany('INSERT INTO department_filter VALUES(?,?)',[(x['department_id'],x['filter_id']) for x in data('filter_applicability')])
  con.executemany('INSERT INTO binding VALUES(?,?,?,?,?)',[(x['product_type_id'],x['attribute_id'],x['approved_filter_ref'] or None,int(x['scope_review']=='true'),j(x)) for x in data('resolved_type_attributes')])
  con.executemany('INSERT INTO keyword VALUES(?,?,?,?)',[(x['keyword_id'],x['department_id'],x['scope_id'],j(x)) for x in data('keywords')])
  con.executemany('INSERT INTO external_mapping VALUES(?,?,?,?,?,?)',[(i,x['internal_id'],x['external_system'],x['verification_status'],0,j(x)) for i,x in enumerate(data('external_taxonomy_mappings'),1)])
  con.executemany('INSERT INTO translation VALUES(?,?,?,?,?,?,?)',[(x['translation_id'],x['entity_id'],x['entity_type'],x['ar'],x['am'],x['en'],x['am_status']) for x in data('translations')])
  # Additional datasets preserved in a generic review ledger; not pretending every domain has production normalized tables.
  for f in sorted((ROOT/'common').glob('*.csv')):
   con.executemany('INSERT INTO reference_record VALUES(?,?,?)',[(f.stem,i,j(x)) for i,x in enumerate(data(f.stem),1)])
  for f in sorted((ROOT/'common').glob('*.json')):
   con.execute('INSERT INTO reference_record VALUES(?,?,?)',(f.stem,1,j(json.loads(f.read_text()))))
  con.commit();assert con.execute('PRAGMA foreign_key_check').fetchall()==[];assert con.execute('PRAGMA integrity_check').fetchone()==('ok',)
  return {n:con.execute(f'SELECT COUNT(*) FROM {n}').fetchone()[0] for n in ('department','category','product_type','unit','attribute','filter','department_filter','binding','explicit_scope_binding','held_scope_binding','keyword','translation','external_mapping','reference_record')}
 except Exception:
  con.close();p.unlink(missing_ok=True);raise
 finally:con.close()
if __name__=='__main__':
 if len(sys.argv)!=2:raise SystemExit('Usage: python engine/build_staging.py NEW_PATH.sqlite')
 print(json.dumps(build(sys.argv[1]),indent=2))
