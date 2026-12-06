# CAT-17 | الأمومة والطفولة (Mother & Baby) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-17` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** النوع، العمر، المقاس.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 6 فئة L2، 9 فئة L3 اختيارية، 17 نوع منتج (`PT`)، 31 خاصية فريدة، 263 ربط خاصية محلول، 5 وسمًا، 3 مجموعة، 14 كلمة مفتاحية، 6 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-17-C0001` (L2 ← `CAT-17`): **مستلزمات تنقل وسفر الرضع** / Baby Travel & Transport Gear — Strollers, travel systems, infant/toddler car seats, ergonomic baby carriers/slings, and diaper/maternity bags.
- `CAT-17-S0001` (L3 ← `CAT-17-C0001`): **عربات الأطفال وأطقم السفر** / Baby Strollers & Travel Systems — Standard, compact foldable, double, and travel-system baby strollers compliant with child weight/harness standards.
- `CAT-17-S0002` (L3 ← `CAT-17-C0001`): **مقاعد السيارة للرضع والأطفال** / Baby & Toddler Car Seats — Rear-facing infant carriers, convertible car seats, and booster seats classified by height (UN R129 / i-Size) or weight (ECE R44/04).
- `CAT-17-S0003` (L3 ← `CAT-17-C0001`): **حمالات الرضع وحقائب الحفاضات** / Baby Carriers & Diaper Bags — Wearable structured baby carriers, wraps/slings, and dedicated diaper/maternity bags (including 3-in-1 and 5-in-1 sets).
- `CAT-17-C0002` (L2 ← `CAT-17`): **أثاث ومستلزمات نوم الرضع** / Nursery Furniture, Sleep & Monitoring — Baby cribs, bassinets, travel cots, changing tables/mats, crib bedding/swaddles, and non-medical audio/video baby monitors.
- `CAT-17-S0004` (L3 ← `CAT-17-C0002`): **أسرّة الرضع والمهاد وطاولات التغيير** / Baby Cribs, Bassinets & Changing Tables — Full-size wooden/metal cribs, bedside co-sleepers, portable travel cots, and diaper changing stations/mats.
- `CAT-17-S0005` (L3 ← `CAT-17-C0002`): **مفروشات سرير الرضيع وأجهزة المراقبة** / Crib Bedding & Baby Monitors — Fitted crib sheets, breathable swaddles, receiving blankets, and consumer audio/video baby monitors (non-medical only).
- `CAT-17-C0003` (L2 ← `CAT-17`): **أدوات ومعدات تغذية الرضع (مادية فقط)** / Baby Feeding Hardware (Non-Consumable) — BPA-free feeding bottles, sippy cups, high chairs, and electric bottle warmers/steam sterilizers. Strictly excludes formula and baby food (EX-01).
- `CAT-17-S0006` (L3 ← `CAT-17-C0003`): **الرضاعات وأكواب التدريب** / BPA-Free Baby Bottles & Sippy Cups — Food-contact-safe glass, PP, or silicone feeding bottles, replacement teats, and spill-proof toddler sippy cups.
- `CAT-17-S0007` (L3 ← `CAT-17-C0003`): **كراسي الطعام وأجهزة التعقيم والتسخين** / High Chairs, Bottle Warmers & Sterilizers — Convertible/foldable baby feeding high chairs and electric/steam bottle warmers and sterilizers (220–240V / USB).
- `CAT-17-C0004` (L2 ← `CAT-17`): **ملابس الرضع والأمومة** / Baby, Toddler & Maternity Apparel — Infant and toddler clothing (0–24M onesies, rompers, layettes) and maternity/nursing clothing (older kids 2Y+ belong to CAT-05).
- `CAT-17-S0008` (L3 ← `CAT-17-C0004`): **ملابس الرضع (0–24 شهرًا)** / Baby & Toddler Clothing (0–24M) — Newborn to 24-month bodysuits, onesies, rompers, sleepers, and cotton layette gift sets.
- `CAT-17-S0009` (L3 ← `CAT-17-C0004`): **ملابس الحمل والرضاعة** / Maternity & Nursing Apparel — Maternity dresses, belly-support leggings, nursing tops, and reusable nursing bras/covers.
- `CAT-17-C0005` (L2 ← `CAT-17`): **مستلزمات استحمام الرضع غير الكهربائية** / Non-Electric Baby Bath Gear — Foldable baby bathtubs, bath support nets/slings, rinse cups, and hooded baby towels. Strictly excludes shampoos, washes, and lotions (EX-04).
- `CAT-17-C0006` (L2 ← `CAT-17`): **معدات أمان وحماية الأطفال بالمنزل** / Childproofing & Home Safety Gear — Pressure/hardware safety gates, bed rails, cabinet latches, outlet covers, and edge/corner guards.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-17-000001` (**عربة أطفال قياسية أو قابلة للطي** / Standard & Compact Baby Stroller — `CAT-17-S0001`): نوع منتج موحد | *مبرر الفصل:* Requires EN 1888 weight tier (15 kg / 22 kg), 5-point harness, folded dimensions, and brake/recline specs.
- `PT-17-000002` (**طقم عربة أطفال متكامل (ترافل سيستم)** / Travel System Stroller Set — `CAT-17-S0001`): نوع منتج موحد | *مبرر الفصل:* Combines stroller chassis + carrycot/infant car seat; requires both EN 1888 and UN R129/R44 verification.
- `PT-17-000003` (**مقعد سيارة للرضع والأطفال** / Infant & Convertible Car Seat — `CAT-17-S0002`): نوع منتج موحد | *مبرر الفصل:* Safety-critical restraint requiring UN R129 (height cm) or ECE R44/04 (weight kg), ISOFIX/belt mounting, and orientation rules.
- `PT-17-000004` (**حمالة أطفال وسلينج** / Ergonomic Baby Carrier & Sling — `CAT-17-S0003`): نوع منتج موحد | *مبرر الفصل:* Requires min/max child weight (kg), hip-healthy M-position ergonomics, and carry positions.
- `PT-17-000005` (**حقيبة حفاضات وطقم حقيبة أمومة** / Diaper Bag & Multi-Piece Maternity Bag Set — `CAT-17-S0003`): نوع منتج موحد | *مبرر الفصل:* High-volume Ethiopian category (3-in-1 portable-bed bags and 5-in-1 sets on Jiji) requiring piece_count, insulated bottle pockets, and changing mat inclusion; distinct from CAT-07 totes.
- `PT-17-000006` (**سرير أطفال ورضع** / Baby Crib & Convertible Cot — `CAT-17-S0004`): نوع منتج موحد | *مبرر الفصل:* Requires internal mattress dimensions, slat spacing safety compliance, adjustable mattress heights, and max child weight.
- `PT-17-000007` (**مهد رضيع وسرير سفر محمول** / Bassinet, Co-Sleeper & Travel Cot — `CAT-17-S0004`): نوع منتج موحد | *مبرر الفصل:* Short-term newborn sleep gear (0–6M bassinet or foldable travel cot) with strict max weight and breathable mesh specs.
- `PT-17-000008` (**طاولة ومفرش تغيير حفاضات** / Baby Changing Table & Reusable Changing Mat — `CAT-17-S0004`): نوع منتج موحد | *مبرر الفصل:* Requires waterproof wipe-clean surface, safety strap/raised edges, and max load rating.
- `PT-17-000009` (**مفروشات سرير الرضيع وقماط** / Crib Bedding, Swaddle & Receiving Blanket — `CAT-17-S0005`): نوع منتج موحد | *مبرر الفصل:* Requires crib-size fitment (e.g., 120x60 cm or 140x70 cm), breathable cotton/muslin fabric, and safe-sleep disclosures.
- `PT-17-000010` (**جهاز مراقبة الرضع (صوت وفيديو)** / Audio & Video Baby Monitor — `CAT-17-S0005`): نوع منتج موحد | *مبرر الفصل:* Non-medical consumer monitoring device requiring connectivity (FHSS/Wi-Fi), power voltage (220–240V/USB), and explicit non-medical disclaimer (excludes SpO2/apnea medical monitors under EX-10).
- `PT-17-000011` (**رضاعة أطفال خالية من BPA وكوب تدريب** / BPA-Free Baby Feeding Bottle & Sippy Cup — `CAT-17-S0006`): نوع منتج موحد | *مبرر الفصل:* Food-contact infant drinking equipment requiring capacity (ml), BPA-free/EN 14350 compliance, teat flow rate (0M+/3M+/6M+), and anti-colic vent specs.
- `PT-17-000012` (**كرسي طعام للأطفال** / Baby High Chair & Convertible Feeding Chair — `CAT-17-S0007`): نوع منتج موحد | *مبرر الفصل:* Heavily traded on Jiji Ethiopia (foldable & 5-in-1 chairs); requires 5-point harness, removable BPA-free tray, and max weight rating.
- `PT-17-000013` (**جهاز تسخين وتعقيم الرضاعات** / Electric Bottle Warmer & Steam Sterilizer — `CAT-17-S0007`): نوع منتج موحد | *مبرر الفصل:* High-demand Ethiopian hardware (e.g., 6-bottle sterilizers, USB warmers on Jiji) requiring bottle capacity, 220–240V/50Hz Ethiopia plug compatibility or USB power, and auto-shutoff.
- `PT-17-000014` (**ملابس رضّع وطقم استقبال مولود (0–24 شهرًا)** / Baby Onesie, Romper & Layette Set (0–24M) — `CAT-17-S0008`): نوع منتج موحد | *مبرر الفصل:* Sized strictly by infant age-months (NB, 0–3M, 3–6M, 6–12M, 12–18M, 18–24M) and height cm; distinct from CAT-05 general children's fashion.
- `PT-17-000015` (**ملابس حمل ورضاعة** / Maternity Dress & Nursing Apparel — `CAT-17-S0009`): نوع منتج موحد | *مبرر الفصل:* Uses adult maternity sizing (S–XXL / EU 36–48) with nursing-access features.
- `PT-17-000016` (**حوض استحمام قابل للطي وشبكة دعم للرضع** / Foldable Baby Bathtub & Bath Support Net — `CAT-17-C0005`): نوع منتج موحد | *مبرر الفصل:* Major Jiji Ethiopia category (4-in-1/6-in-1 foldable tubs and mesh slings); non-electric physical bath hardware only (excludes EX-04 baby washes).
- `PT-17-000017` (**بوابة أمان وحاجز سرير وواقيات زوايا** / Baby Safety Gate, Bed Rail & Corner Guards — `CAT-17-C0006`): نوع منتج موحد | *مبرر الفصل:* Requires adjustable width range (cm), mounting type (pressure vs hardware), and height specifications.

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "allowed_variant_axes": [
    {
      "attribute_id": "ATTR-17-003",
      "axis": "size",
      "applies_to": [
        "PT-17-000009",
        "PT-17-000014",
        "PT-17-000015",
        "PT-17-000017"
      ],
      "rule": "Primary purchase axis for baby clothing (0–3M..18–24M), maternity wear (S–XXL), crib bedding sizes, and safety gate widths."
    },
    {
      "attribute_id": "ATTR-17-004",
      "axis": "color",
      "applies_to": "ALL_CAT_17",
      "rule": "Visual colorway option across strollers, car seats, diaper bags, bathtubs, and apparel."
    },
    {
      "attribute_id": "ATTR-17-013",
      "axis": "bottle_capacity_ml",
      "applies_to": [
        "PT-17-000011"
      ],
      "rule": "Allowed when the same bottle model is sold in 150 ml vs 240 ml vs 330 ml."
    },
    {
      "attribute_id": "ATTR-17-020",
      "axis": "piece_count",
      "applies_to": [
        "PT-17-000005",
        "PT-17-000014",
        "PT-17-000016"
      ],
      "rule": "Allowed when identical set line is sold as 3-in-1 vs 5-in-1 diaper bag or 4-in-1 vs 6-in-1 bath tub set."
    }
  ],
  "split_to_new_master_product_if": [
    "Car seat safety standard or mounting changes (e.g., UN R129 i-Size ISOFIX vs belt-only ECE R44/04).",
    "Feeding bottle material changes (Glass vs Polypropylene vs Silicone).",
    "Electrical power model changes (manual vs electric bottle warmer/sterilizer)."
  ],
  "cartesian_guardrail": "Instantiate only real manufacturer/merchant variants; never generate invalid Age x Size combinations.",
  "offer_layer_separation": "Used car seats MUST be blocked on the Offer layer for crash-history safety even though 'Used' is a general platform condition; price (ETB/USD), stock, city, and merchant SKU remain on the Offer layer."
}
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `vehicle_child_restraint_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `mattress_crib_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `electrical_grid_compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-17
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (446 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
