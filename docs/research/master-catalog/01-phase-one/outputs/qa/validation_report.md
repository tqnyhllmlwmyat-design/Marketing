# تقرير التحقق الآلي (Automated Validation Report)

- **إجمالي الاختبارات:** 10 | **ناجح (PASS):** 10 | **فاشل (FAIL):** 0

| المعرف | المرجع | الوصف | الحالة | التفاصيل |
|---|---|---|---|---|
| QA-001 | REQ-PC-002 | Exact 20 approved departments (CAT-01..CAT-20) | **PASS** | count=20 |
| QA-002 | REQ-PC-004 | No duplicate category IDs, no orphan parents, depth strictly L2/L3 (no L4) | **PASS** | cats=288, dups=0, orphans=0, bad_levels=0 |
| QA-003 | REQ-PC-004 | Unique Product Type IDs & canonical keys, valid parent category FK | **PASS** | pts=351, dup_ids=0, dup_keys=0, orphans=0 |
| QA-004 | REQ-MDM-001 | Every Product Type covered in resolved_type_attributes with valid FKs | **PASS** | unique_attrs=388, resolved_bindings=4977, missing_pts=0 |
| QA-005 | REQ-PC-006 | Cross-department overlap matrix covers all 190 unordered pairs | **PASS** | pairs=190 |
| QA-006 | REQ-PC-002 | All 20 department directories contain all 14 required files (280 files) | **PASS** | dept_files=280 |
| QA-007 | REQ-SFS-009 | Negative OR/AND test: Red 64GB + Blue 128GB must NOT match Red AND 128GB | **PASS** | matches=0 |
| QA-008 | REQ-SFS-009 | Negative Offer test: Cheap in Hawassa + Expensive in Bole must NOT match Price<=30000 AND Bole | **PASS** | matches=0 |
| QA-009 | REQ-SFS-011 | Single Master Product deduplication across multiple merchant offers | **PASS** | offers=2, unique_masters=1 |
| QA-010 | REQ-MDM-003 | GS1 GTIN-13 check-digit algorithm validation (positive & negative) | **PASS** | 4006381333931=True, 4006381333932=False |