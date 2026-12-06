# نموذج البيانات المنطقي والمعرفات (Logical Data Model & Data Lineage)

## 1. الكيانات الأساسية والعلاقات (Entity-Relationship & Cardinality)
- `TaxonomyNode` (1) ──< (N) `TaxonomyNode` (self-referencing `parent_id`: L1 Department `CAT-NN` → L2 Category `CAT-NN-CXXXX` → optional L3 Subcategory `CAT-NN-SXXXX`; **L4 محظور**).
- `TaxonomyNode` (1) ──< (N) `ProductType` (`PT-NN-XXXXXX`، يرتبط بعقدة L2 أو L3 واحدة فقط كمسار تنقل مركزي).
- `ProductType` (M) ──< (N) `AttributeDefinition` (`ATTR-XXXX`) عبر `TypeAttributeMap` مع وراثة صريحة في `resolved_type_attributes.csv`.
- `Brand` (`BRD-XXXX`) / `Manufacturer` (`MFR-XXXX`) ──< (N) `Model` (`MDL-XXXXXX`) ──< (N) `MasterProduct` (`MP-XXXXXX`).
- `MasterProduct` (1) ──< (N) `Variant` (`VAR-XXXXXXXX`, محاور شراء فعلية فقط، مع منع حاصل الضرب الديكارتي الأعمى).
- `MasterProduct` / `Variant` (1) ──< (N) `CommercialIdentifier` (`GTIN`, `MPN`, `ISBN-13` مع تحقق Check Digit، منفصل تمامًا عن `merchant_sku` و`IMEI/Serial`).
- `Merchant` (`MRC-XXXX`) (1) ──< (N) `Store` (`STR-XXXX`) (1) ──< (N) `Offer` (`OFR-XXXXXXXX`, يرتبط بـ `variant_id` محدد).
- `Offer` (1) ──< (N) `StockLocation` (`STL-XXXX`) ──< (N) `StockQuantity` (الكمية المتوفرة حسب الإقليم/المدينة/المستودع).
- `Merchant` (1) ──< (N) `MerchantExternalMapping` (`external_system`, `external_sku`, `external_name` → `master_product_id` / `variant_id` / `offer_id`).
- `MasterProduct` (M) ──< (N) `ControlledTag` (`TAG-XXXX`) & `Collection` (`COL-XXXX`) دون تكرار المنتج.
- `CompatibilityRelation`: علاقة موجهة (`source_pt` → `target_pt`, حالة `compatible / incompatible / unknown`, لا يُعرض `unknown` كمتوافق).
- `Translation` (`TR-XXXXX`), `Evidence` (`SRC-XXXX`), `ReviewQueue`, `MergeHistory` (دمج مع حفظ التاريخ وإعادة التوجيه `alias/redirect`), `AuditLog`.

## 2. مسار تدفق البيانات (Data Lineage)
`Source (OEM / GS1 / Merchant CSV / Manual)` → `Normalization (Units, Sizes, Dictionaries, Trilingual Keys)` → `Deduplication & Identity Check (GTIN / Brand+MPN / Model)` → `Admin Review & Approval` → `Central Master Publish` → `Search Indexing Engine (Non-semantic, Trilingual, Single-Master Deduplicated)`.
