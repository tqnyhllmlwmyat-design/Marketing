import csv
import json
import shutil
import tempfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def validate_catalog(cat_root: Path):
    """Independent validator returning list of (check_id, passed, details)."""
    checks = []
    def chk(cid, ok, msg):
        checks.append((cid, bool(ok), msg))

    depts = list(csv.DictReader(open(cat_root / "common/departments.csv", encoding="utf-8")))
    dept_ids = [d["department_id"] for d in depts]
    expected_depts = [f"CAT-{i:02d}" for i in range(1, 21)]
    chk("CHK-DEPTS-20", dept_ids == expected_depts, f"depts={len(dept_ids)}")

    cats = list(csv.DictReader(open(cat_root / "common/categories.csv", encoding="utf-8")))
    cat_ids = [c["category_id"] for c in cats]
    dup_cats = [k for k, v in Counter(cat_ids).items() if v > 1]
    bad_lvl = [c["category_id"] for c in cats if c["level"] not in ("2", "3")]
    orphan_cats = [c["category_id"] for c in cats if c["parent_id"] not in (set(expected_depts) | set(cat_ids))]
    chk("CHK-CAT-INTEGRITY", not dup_cats and not bad_lvl and not orphan_cats, f"dups={len(dup_cats)}, bad_lvl={len(bad_lvl)}, orphans={len(orphan_cats)}")

    pts = list(csv.DictReader(open(cat_root / "common/product_types.csv", encoding="utf-8")))
    pt_ids = [p["product_type_id"] for p in pts]
    orphan_pts = [p["product_type_id"] for p in pts if p["parent_node_id"] not in set(cat_ids)]
    chk("CHK-PT-FK", not orphan_pts and len(pt_ids) == len(set(pt_ids)), f"pts={len(pts)}, orphans={len(orphan_pts)}")

    # PRE-07: type_attribute_map must NOT be byte-identical to resolved_type_attributes
    tam_bytes = (cat_root / "common/type_attribute_map.csv").read_bytes()
    res_bytes = (cat_root / "common/resolved_type_attributes.csv").read_bytes()
    chk("CHK-PRE07-SEPARATION", tam_bytes != res_bytes, "type_attribute_map.csv != resolved_type_attributes.csv")

    # PRE-08: external_taxonomy_mappings must have non-empty external_id, version, external_path
    ext = list(csv.DictReader(open(cat_root / "common/external_taxonomy_mappings.csv", encoding="utf-8")))
    blank_ext = sum(1 for r in ext if not r["external_id"].strip() or not r["version"].strip() or not r["external_path"].strip())
    chk("CHK-PRE08-EXTMAP", blank_ext == 0, f"blank_ext={blank_ext}")

    # PRE-02/03: all 20 departments must have >=1 keyword and >=1 synonym
    kws = list(csv.DictReader(open(cat_root / "common/keywords.csv", encoding="utf-8")))
    syns = list(csv.DictReader(open(cat_root / "common/synonyms.csv", encoding="utf-8")))
    kw_depts = {k["department_id"] for k in kws}
    syn_depts = {s["department_scope"] for s in syns}
    chk("CHK-KW-20DEPTS", set(expected_depts).issubset(kw_depts), f"kw_depts={len(kw_depts)}")
    chk("CHK-SYN-20DEPTS", set(expected_depts).issubset(syn_depts), f"syn_depts={len(syn_depts)}")

    # RBAC security checks
    rbac = {(r["actor_role"], r["action"]): r["allow_or_deny"] for r in csv.DictReader(open(cat_root / "common/roles_permissions.csv", encoding="utf-8"))}
    chk("CHK-RBAC-GUEST", rbac.get(("Guest", "complete_checkout")) == "DENY", "Guest cannot checkout")
    chk("CHK-RBAC-MERCHANT", rbac.get(("Store_Owner", "approve_central_item")) == "DENY", "Store_Owner cannot approve central item")

    # Overlap 190 pairs
    ov = list(csv.DictReader(open(cat_root / "common/cross_department_overlap.csv", encoding="utf-8")))
    chk("CHK-OVERLAP-190", len(ov) == 190, f"pairs={len(ov)}")

    # Units separation: W vs Wh
    uoms = {u["canonical_key"]: u["dimension"] for u in csv.DictReader(open(cat_root / "common/measurement_units.csv", encoding="utf-8"))}
    chk("CHK-UOM-W-WH", uoms.get("watt") != uoms.get("watt_hour"), f"W={uoms.get('watt')}, Wh={uoms.get('watt_hour')}")

    return checks

def valid_gtin(code):
    if not code.isdigit() or len(code) not in (8, 12, 13, 14):
        return False
    digits = [int(c) for c in code]
    total = sum(d * (3 if (len(digits) - 1 - i) % 2 == 1 else 1) for i, d in enumerate(digits[:-1]))
    return (10 - (total % 10)) % 10 == digits[-1]

def valid_isbn13(code):
    return len(code) == 13 and code.startswith(("978", "979")) and valid_gtin(code)

def sanitize_csv_cell(val: str) -> str:
    s = str(val)
    if s and s[0] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + s
    return s

def main():
    test_log = []
    # 1. Run core catalog checks
    for cid, ok, msg in validate_catalog(ROOT):
        test_log.append({"test_id": cid, "layer": "catalog_data", "status": "PASS" if ok else "FAIL", "details": msg})

    # 2. Identifier & Sanitization Tests
    test_log.append({"test_id": "TST-ID-GTIN", "layer": "identifier", "status": "PASS" if (valid_gtin("4006381333931") and not valid_gtin("4006381333932")) else "FAIL", "details": "GTIN-13 valid & invalid check"})
    test_log.append({"test_id": "TST-ID-ISBN13", "layer": "identifier", "status": "PASS" if (valid_isbn13("9780134685991") and not valid_isbn13("9780134685992")) else "FAIL", "details": "ISBN-13 valid & invalid check"})
    test_log.append({"test_id": "TST-CSV-INJ", "layer": "security", "status": "PASS" if sanitize_csv_cell("=CMD()").startswith("'") else "FAIL", "details": "CSV formula injection sanitized"})

    # 3. TECH-0001 Idempotency & Stale Timestamp Simulation
    stored = {"last_synced_at": "2026-12-01T10:00:00Z", "seen_keys": {"IDEM-100"}, "available_qty": 5}
    def apply_sync(ev):
        if ev["idempotency_key"] in stored["seen_keys"]:
            return "REJECTED_DUPLICATE"
        if ev["timestamp"] < stored["last_synced_at"]:
            return "REJECTED_STALE"
        return "APPLIED"
    s1 = apply_sync({"idempotency_key": "IDEM-100", "timestamp": "2026-12-01T11:00:00Z"}) == "REJECTED_DUPLICATE"
    s2 = apply_sync({"idempotency_key": "IDEM-101", "timestamp": "2026-12-01T09:00:00Z"}) == "REJECTED_STALE"
    test_log.append({"test_id": "TST-SYNC-IDEM-STALE", "layer": "integration_contract", "status": "PASS" if (s1 and s2) else "FAIL", "details": "Duplicate & stale sync events rejected (PROPOSED_DESIGN_TEST)"})

    # 4. Mutation Tests (10 deliberate fault injections in isolated /tmp copy)
    mutations = [
        ("MUT-01-DUP-CAT", "common/categories.csv", lambda rows: rows + [rows[0]], "CHK-CAT-INTEGRITY"),
        ("MUT-02-L4-CAT", "common/categories.csv", lambda rows: rows + [{**rows[0], "category_id": "CAT-01-L4", "level": "4"}], "CHK-CAT-INTEGRITY"),
        ("MUT-03-ORPHAN-PT", "common/product_types.csv", lambda rows: rows + [{**rows[0], "product_type_id": "PT-99-999999", "parent_node_id": "CAT-99-C9999"}], "CHK-PT-FK"),
        ("MUT-04-BLANK-EXT", "common/external_taxonomy_mappings.csv", lambda rows: rows + [{**rows[0], "external_id": ""}], "CHK-PRE08-EXTMAP"),
        ("MUT-05-DROP-KW", "common/keywords.csv", lambda rows: [r for r in rows if r["department_id"] != "CAT-20"], "CHK-KW-20DEPTS"),
        ("MUT-06-DROP-SYN", "common/synonyms.csv", lambda rows: [r for r in rows if r["department_scope"] != "CAT-15"], "CHK-SYN-20DEPTS"),
        ("MUT-07-GUEST-CHK", "common/roles_permissions.csv", lambda rows: [{**r, "allow_or_deny": "ALLOW"} if (r["actor_role"]=="Guest" and r["action"]=="complete_checkout") else r for r in rows], "CHK-RBAC-GUEST"),
        ("MUT-08-MERCH-APR", "common/roles_permissions.csv", lambda rows: [{**r, "allow_or_deny": "ALLOW"} if (r["actor_role"]=="Store_Owner" and r["action"]=="approve_central_item") else r for r in rows], "CHK-RBAC-MERCHANT"),
        ("MUT-09-OV-189", "common/cross_department_overlap.csv", lambda rows: rows[:-1], "CHK-OVERLAP-190"),
        ("MUT-10-W-WH-MIX", "common/measurement_units.csv", lambda rows: [{**r, "dimension": "Electrical Power"} if r["canonical_key"]=="watt_hour" else r for r in rows], "CHK-UOM-W-WH"),
    ]

    mutation_results = []
    with tempfile.TemporaryDirectory(prefix="mutaz_mut_") as tmpdir:
        for mid, rel_file, mut_fn, expected_fail_chk in mutations:
            troot = Path(tmpdir) / mid
            shutil.copytree(ROOT / "common", troot / "common")
            fpath = troot / rel_file
            orig_rows = list(csv.DictReader(open(fpath, encoding="utf-8")))
            mut_rows = mut_fn(orig_rows)
            with open(fpath, "w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(orig_rows[0].keys()))
                w.writeheader()
                w.writerows(mut_rows)
            res = dict((cid, ok) for cid, ok, _ in validate_catalog(troot))
            caught = not res.get(expected_fail_chk, True)
            mutation_results.append({"mutation_id": mid, "expected_fail_check": expected_fail_chk, "caught": caught, "status": "PASS" if caught else "FAIL"})

    all_passed = all(t["status"] == "PASS" for t in test_log) and all(m["status"] == "PASS" for m in mutation_results)
    out = {
        "executed_at": datetime.now(timezone.utc).isoformat(),
        "total_functional_tests": len(test_log),
        "passed_functional_tests": sum(1 for t in test_log if t["status"] == "PASS"),
        "total_mutation_tests": len(mutation_results),
        "caught_mutations": sum(1 for m in mutation_results if m["caught"]),
        "overall_status": "PASS" if all_passed else "FAIL",
        "functional_tests": test_log,
        "mutation_tests": mutation_results
    }
    with open(ROOT / "qa/test_results.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"Phase 2 Tests: functional={out['passed_functional_tests']}/{out['total_functional_tests']} PASS | mutations={out['caught_mutations']}/{out['total_mutation_tests']} CAUGHT | overall={out['overall_status']}")

if __name__ == "__main__":
    main()
