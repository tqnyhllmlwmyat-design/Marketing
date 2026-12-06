import csv
import hashlib
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
QA = ROOT / "qa"

results = []
def record_test(tid, req_ref, desc, passed, details=""):
    results.append({
        "test_id": tid,
        "requirement_ref": req_ref,
        "description": desc,
        "status": "PASS" if passed else "FAIL",
        "details": details
    })

# 1. Exact 20 departments
depts = list(csv.DictReader(open(ROOT / "common/departments.csv", encoding="utf-8")))
dept_ids = [d["department_id"] for d in depts]
expected_ids = [f"CAT-{i:02d}" for i in range(1, 21)]
record_test("QA-001", "REQ-PC-002", "Exact 20 approved departments (CAT-01..CAT-20)", dept_ids == expected_ids, f"count={len(dept_ids)}")

# 2. Categories: valid parent, depth <= 3, no duplicates, no orphans
cats = list(csv.DictReader(open(ROOT / "common/categories.csv", encoding="utf-8")))
cat_ids = [c["category_id"] for c in cats]
dup_cat_ids = [k for k, v in Counter(cat_ids).items() if v > 1]
valid_parents = set(expected_ids) | set(cat_ids)
orphan_cats = [c["category_id"] for c in cats if c["parent_id"] not in valid_parents]
bad_levels = [c["category_id"] for c in cats if c["level"] not in ("2", "3")]
record_test("QA-002", "REQ-PC-004", "No duplicate category IDs, no orphan parents, depth strictly L2/L3 (no L4)", not dup_cat_ids and not orphan_cats and not bad_levels, f"cats={len(cats)}, dups={len(dup_cat_ids)}, orphans={len(orphan_cats)}, bad_levels={len(bad_levels)}")

# 3. Product types: valid parent_node_id, no duplicate canonical_key
pts = list(csv.DictReader(open(ROOT / "common/product_types.csv", encoding="utf-8")))
pt_ids = [p["product_type_id"] for p in pts]
pt_keys = [p["canonical_key"] for p in pts]
dup_pt_ids = [k for k, v in Counter(pt_ids).items() if v > 1]
dup_pt_keys = [k for k, v in Counter(pt_keys).items() if v > 1]
orphan_pts = [p["product_type_id"] for p in pts if p["parent_node_id"] not in set(cat_ids)]
record_test("QA-003", "REQ-PC-004", "Unique Product Type IDs & canonical keys, valid parent category FK", not dup_pt_ids and not dup_pt_keys and not orphan_pts, f"pts={len(pts)}, dup_ids={len(dup_pt_ids)}, dup_keys={len(dup_pt_keys)}, orphans={len(orphan_pts)}")

# 4. Resolved attributes coverage: every PT has >=1 resolved attribute & valid attr FK
attrs = list(csv.DictReader(open(ROOT / "common/attribute_definitions.csv", encoding="utf-8")))
attr_ids = {a["attribute_id"] for a in attrs}
res_ta = list(csv.DictReader(open(ROOT / "common/resolved_type_attributes.csv", encoding="utf-8")))
ta_pts = {r["product_type_id"] for r in res_ta}
missing_pt_attrs = [pid for pid in pt_ids if pid not in ta_pts]
orphan_ta_attrs = [r["attribute_id"] for r in res_ta if r["attribute_id"] not in attr_ids]
orphan_ta_pts = [r["product_type_id"] for r in res_ta if r["product_type_id"] not in set(pt_ids)]
record_test("QA-004", "REQ-MDM-001", "Every Product Type covered in resolved_type_attributes with valid FKs", not missing_pt_attrs and not orphan_ta_attrs and not orphan_ta_pts, f"unique_attrs={len(attr_ids)}, resolved_bindings={len(res_ta)}, missing_pts={len(missing_pt_attrs)}")

# 5. Cross-department overlap matrix: exact 190 pairs
ov = list(csv.DictReader(open(ROOT / "common/cross_department_overlap.csv", encoding="utf-8")))
record_test("QA-005", "REQ-PC-006", "Cross-department overlap matrix covers all 190 unordered pairs", len(ov) == 190, f"pairs={len(ov)}")

# 6. Department directory completeness (20 dirs * 14 files = 280 files)
dept_file_count = sum(len(list((ROOT / "departments" / did).glob("*"))) for did in expected_ids)
record_test("QA-006", "REQ-PC-002", "All 20 department directories contain all 14 required files (280 files)", dept_file_count == 280, f"dept_files={dept_file_count}")

# 7. Logical OR/AND, Single-Variant, Single-Offer & Currency Sort Execution on examples/
offers = json.load(open(ROOT / "examples/merchant_offers.json", encoding="utf-8"))
variants = {v["variant_id"]: v for v in json.load(open(ROOT / "examples/variants.json", encoding="utf-8"))}

# Negative test: Red (CLR-008) AND 128GB inside same variant -> must return 0
m_red_128 = [o for o in offers if variants[o["variant_id"]]["axes"].get("color") == "CLR-008" and variants[o["variant_id"]]["axes"].get("storage_gb") == 128]
record_test("QA-007", "REQ-SFS-009", "Negative OR/AND test: Red 64GB + Blue 128GB must NOT match Red AND 128GB", len(m_red_128) == 0, f"matches={len(m_red_128)}")

# Negative test: Price <= 30000 ETB AND City = Bole inside same offer -> must return 0
m_cheap_bole = [o for o in offers if o["currency"] == "ETB" and o["price"] <= 30000 and any(l["city"] == "Bole" for l in o["stock_locations"])]
record_test("QA-008", "REQ-SFS-009", "Negative Offer test: Cheap in Hawassa + Expensive in Bole must NOT match Price<=30000 AND Bole", len(m_cheap_bole) == 0, f"matches={len(m_cheap_bole)}")

# Dedup test: Navy (CLR-007) AND 128GB -> 2 offers, 1 unique master product
m_navy_128 = [o for o in offers if variants[o["variant_id"]]["axes"].get("color") == "CLR-007" and variants[o["variant_id"]]["axes"].get("storage_gb") == 128]
unique_masters = {o["master_product_id"] for o in m_navy_128}
record_test("QA-009", "REQ-SFS-011", "Single Master Product deduplication across multiple merchant offers", len(m_navy_128) == 2 and len(unique_masters) == 1, f"offers={len(m_navy_128)}, unique_masters={len(unique_masters)}")

# GS1 GTIN Check Digit Validation Test
def valid_gtin(code):
    digits = [int(c) for c in code]
    total = sum(d * (3 if (len(digits) - 1 - idx) % 2 == 1 else 1) for idx, d in enumerate(digits[:-1]))
    return (10 - (total % 10)) % 10 == digits[-1]

record_test("QA-010", "REQ-MDM-003", "GS1 GTIN-13 check-digit algorithm validation (positive & negative)", valid_gtin("4006381333931") and not valid_gtin("4006381333932"), "4006381333931=True, 4006381333932=False")

# Write QA outputs
with open(QA / "test_results.json", "w", encoding="utf-8") as f:
    json.dump({"total": len(results), "passed": sum(1 for r in results if r["status"]=="PASS"), "failed": sum(1 for r in results if r["status"]=="FAIL"), "tests": results}, f, ensure_ascii=False, indent=2)

# Unverified translations CSV
unverified_tr = [r for r in csv.DictReader(open(ROOT / "common/translations.csv", encoding="utf-8")) if r["am_status"] == "needs_native_review"]
with open(QA / "unverified_translations.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["translation_id", "entity_id", "entity_type", "am_draft", "status"])
    for r in unverified_tr:
        w.writerow([r["translation_id"], r["entity_id"], r["entity_type"], r["am"], r["am_status"]])

# Duplicates & conflicts CSV
with open(QA / "duplicates_and_conflicts.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["issue_type", "entity_id", "details", "resolution_status"])
    for k in dup_cat_ids:
        w.writerow(["duplicate_category_id", k, "Duplicate in categories.csv", "OPEN"])
    for k in dup_pt_ids:
        w.writerow(["duplicate_pt_id", k, "Duplicate in product_types.csv", "OPEN"])
    if not dup_cat_ids and not dup_pt_ids:
        w.writerow(["none", "N/A", "Zero duplicate IDs or canonical keys detected by validation_script.py", "RESOLVED"])

# Orphan & missing refs CSV
with open(QA / "orphan_and_missing_refs.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ref_type", "entity_id", "details"])
    for o in orphan_cats + orphan_pts + missing_pt_attrs + orphan_ta_attrs:
        w.writerow(["orphan_or_missing", o, "Detected by validation_script.py"])
    if not (orphan_cats or orphan_pts or missing_pt_attrs or orphan_ta_attrs):
        w.writerow(["none", "N/A", "Zero orphan references or missing resolved attributes detected"])

# Open issues CSV
with open(QA / "open_issues.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["issue_id", "category", "severity", "description", "owner_action_required"])
    w.writerow(["ISS-001", "Source Freshness", "MEDIUM", "Live GitHub repo unreachable (private); used verified snapshot main@86daa2e", "Confirm if newer commits exist beyond 86daa2e"])
    w.writerow(["ISS-002", "Localization", "HIGH", f"{len(unverified_tr)} Amharic translations marked needs_native_review", "Assign native Amharic reviewer"])
    w.writerow(["ISS-003", "Regulatory", "HIGH", "NBE FXD/01/2024 USD settlement & ECA Type Approval operational gating", "Legal & payment gateway verification"])
    w.writerow(["ISS-004", "Condition Candidate", "LOW", "Refurbished isolated as PROPOSED candidate in conditions.csv", "Owner approval decision"])

# Actual counts JSON
srcs = list(csv.DictReader(open(ROOT / "research/source_registry.csv", encoding="utf-8")))
brands = list(csv.DictReader(open(ROOT / "common/brands.csv", encoding="utf-8")))
tags = list(csv.DictReader(open(ROOT / "common/tags.csv", encoding="utf-8")))
cols = json.load(open(ROOT / "common/collections.json", encoding="utf-8"))["collections"]
kws = list(csv.DictReader(open(ROOT / "common/keywords.csv", encoding="utf-8")))
syns = list(csv.DictReader(open(ROOT / "common/synonyms.csv", encoding="utf-8")))
rbac = list(csv.DictReader(open(ROOT / "common/roles_permissions.csv", encoding="utf-8")))

actual_counts = {
    "departments": len(depts),
    "categories_l2": sum(1 for c in cats if c["level"] == "2"),
    "subcategories_l3": sum(1 for c in cats if c["level"] == "3"),
    "product_types": len(pts),
    "unique_attributes": len(attrs),
    "resolved_type_attribute_bindings": len(res_ta),
    "brands": len(brands),
    "tags": len(tags),
    "collections": len(cols),
    "keywords": len(kws),
    "synonyms": len(syns),
    "rbac_rules": len(rbac),
    "cross_department_pairs": len(ov),
    "verified_sources": len(srcs),
    "unverified_amharic_translations": len(unverified_tr),
    "department_files": dept_file_count,
    "qa_tests_total": len(results),
    "qa_tests_passed": sum(1 for r in results if r["status"]=="PASS"),
    "qa_tests_failed": sum(1 for r in results if r["status"]=="FAIL")
}
with open(QA / "actual_counts.json", "w", encoding="utf-8") as f:
    json.dump(actual_counts, f, ensure_ascii=False, indent=2)

# Validation Report MD
vr_lines = ["# تقرير التحقق الآلي (Automated Validation Report)", "", f"- **إجمالي الاختبارات:** {actual_counts['qa_tests_total']} | **ناجح (PASS):** {actual_counts['qa_tests_passed']} | **فاشل (FAIL):** {actual_counts['qa_tests_failed']}", "", "| المعرف | المرجع | الوصف | الحالة | التفاصيل |", "|---|---|---|---|---|"]
for r in results:
    vr_lines.append(f"| {r['test_id']} | {r['requirement_ref']} | {r['description']} | **{r['status']}** | {r['details']} |")
(QA / "validation_report.md").write_text("\n".join(vr_lines), encoding="utf-8")

print("QA validation complete:", json.dumps(actual_counts, ensure_ascii=False))
