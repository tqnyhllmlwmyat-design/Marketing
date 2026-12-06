# CAT-19 | أدوات العناية الشخصية (Personal Care Tools) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-19` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** النوع، الاستخدام، مصدر الطاقة.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 5 فئة L2، 4 فئة L3 اختيارية، 16 نوع منتج (`PT`)، 8 خاصية فريدة، 118 ربط خاصية محلول، 6 وسمًا، 4 مجموعة، 14 كلمة مفتاحية، 6 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-19-C0001` (L2 ← `CAT-19`): **أدوات تصفيف الشعر الكهربائية** / Electric Hair Styling Tools — 
- `CAT-19-S0001` (L3 ← `CAT-19-C0001`): **مجففات الشعر** / Hair Dryers — 
- `CAT-19-S0002` (L3 ← `CAT-19-C0001`): **مكواة فرد وتمويج الشعر والفرش الحرارية** / Hair Straighteners, Curlers & Hot Brushes — 
- `CAT-19-C0002` (L2 ← `CAT-19`): **أدوات الحلاقة وقص الشعر وإزالة الشعر** / Shaving, Clipping & Hair Removal Tools — 
- `CAT-19-S0003` (L3 ← `CAT-19-C0002`): **ماكينات قص الشعر وتحديد اللحية والحلاقة الكهربائية** / Electric Clippers, Trimmers & Shavers — 
- `CAT-19-S0004` (L3 ← `CAT-19-C0002`): **أمواس الحلاقة اليدوية والشفرات وأجهزة إزالة الشعر** / Manual Razors, Blades & Epilators — 
- `CAT-19-C0003` (L2 ← `CAT-19`): **أدوات الشعر والأظافر والعناية اليدوية** / Manual Hair, Nail & Grooming Tools — 
- `CAT-19-C0004` (L2 ← `CAT-19`): **أدوات العناية بالفم (الأجهزة والفرش)** / Oral Care Hardware — 
- `CAT-19-C0005` (L2 ← `CAT-19`): **أدوات الاستحمام والتدليك اليدوي والموازين الشخصية** / Non-Medical Wellness, Bath & Bathroom Scales — 

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-19-000001` (**مجفف شعر كهربائي** / Electric Hair Dryer — `CAT-19-S0001`): نوع منتج موحد | *مبرر الفصل:* High-wattage airflow tool (1200W-2400W) requiring 220-240V/50Hz verification, heat/speed settings, and concentrator/diffuser attachment specs.
- `PT-19-000002` (**مكواة فرد الشعر (سيراميك / تيتانيوم)** / Hair Straightener (Flat Iron) — `CAT-19-S0002`): نوع منتج موحد | *مبرر الفصل:* Defined by plate material (ceramic, titanium, tourmaline), plate width (mm), and max temperature (°C).
- `PT-19-000003` (**مكواة تمويج الشعر أو فرشاة حرارية** / Curling Iron / Wand & Hot Air Brush — `CAT-19-S0002`): نوع منتج موحد | *مبرر الفصل:* Defined by barrel diameter (mm), thermal coating, and swivel-cord/auto-shutoff safety specs.
- `PT-19-000004` (**ماكينة قص شعر كهربائية (حلاقة رأس)** / Electric Hair Clipper — `CAT-19-S0003`): نوع منتج موحد | *مبرر الفصل:* Heavy-duty head-hair cutting tool (e.g., Wahl Magic Clip, Kemei KM-2273) with taper lever, RPM, and multi-size guide combs.
- `PT-19-000005` (**ماكينة تحديد اللحية والجسم والأنف (تريمر)** / Beard, Body & Nose Trimmer — `CAT-19-S0003`): نوع منتج موحد | *مبرر الفصل:* Precision grooming/detailing tools (including 3-in-1/10-in-1 multi-grooming kits) with fine length increments (0.2-20 mm).
- `PT-19-000006` (**ماكينة حلاقة كهربائية (دوّارة / شبكية)** / Electric Shaver (Rotary & Foil) — `CAT-19-S0003`): نوع منتج موحد | *مبرر الفصل:* Close skin-shaving devices (e.g., Philips AquaTouch 1000, Kemei KM-773) defined by foil vs rotary head type and IPX7 wet/dry rating.
- `PT-19-000007` (**موس حلاقة يدوي وشفرات معدنية بديلة** / Manual Safety / Cartridge Razor & Replacement Blades — `CAT-19-S0004`): نوع منتج موحد | *مبرر الفصل:* Non-powered shaving hardware requiring blade-mount compatibility (double-edge DE vs proprietary cartridge) and pack count.
- `PT-19-000008` (**جهاز إزالة الشعر الكهربائي (إبيليتور)** / Electric Epilator — `CAT-19-S0004`): نوع منتج موحد | *مبرر الفصل:* Mechanical tweezer-disc hair removal tool distinct from chemical depilatory creams (EX-04) and medical lasers (EX-10).
- `PT-19-000009` (**فرشاة شعر أو مشط يدوي** / Manual Hairbrush & Comb — `CAT-19-C0003`): نوع منتج موحد | *مبرر الفصل:* Non-electric grooming tools (detangling brushes, wide-tooth Afro/curl combs, boar-bristle brushes) distinct from CAT-09 wearable clips.
- `PT-19-000010` (**مقص أظافر وطقم مانيكير وباديكير معدني** / Nail Clipper & Metal Manicure/Pedicure Set — `CAT-19-C0003`): نوع منتج موحد | *مبرر الفصل:* Stainless-steel nail care hardware (clippers, cuticle pushers, files, non-chemical sets) defined by piece count and steel grade.
- `PT-19-000011` (**ملقط حواجب ومقص حلاقة ومرآة عناية شخصية** / Tweezers, Grooming Shears & Personal Mirror — `CAT-19-C0003`): نوع منتج موحد | *مبرر الفصل:* Precision manual grooming tools and tabletop/handheld magnifying vanity mirrors (optionally LED-lit).
- `PT-19-000012` (**فرشاة أسنان كهربائية ورؤوس بديلة** / Electric Toothbrush & Replacement Brush Heads — `CAT-19-C0004`): نوع منتج موحد | *مبرر الفصل:* Powered oral hardware (sonic or oscillating-rotating) requiring brush-head compatibility, brushing modes, and waterproof rating.
- `PT-19-000013` (**فرشاة أسنان يدوية ومكشطة لسان** / Manual Toothbrush & Tongue Scraper — `CAT-19-C0004`): نوع منتج موحد | *مبرر الفصل:* Non-powered oral care hardware specified by bristle softness (ultra-soft, soft, medium) and pack count; excludes toothpaste (EX-04).
- `PT-19-000014` (**جهاز خيط أسنان مائي (مضخة تنظيف الفم)** / Dental Water Flosser (Oral Irrigator) — `CAT-19-C0004`): نوع منتج موحد | *مبرر الفصل:* High-demand item on Jiji Ethiopia; specified by water tank capacity (ml), pressure PSI modes, nozzle count, and IPX7 rating.
- `PT-19-000015` (**أداة تدليك يدوية وليفة أو فرشاة استحمام** / Manual Massage Roller & Bath Sponge/Brush — `CAT-19-C0005`): نوع منتج موحد | *مبرر الفصل:* Non-electric bath exfoliation and manual jade/gua-sha/wooden rollers; excludes soaps (EX-04) and electrical TENS devices (EX-10).
- `PT-19-000016` (**ميزان حمام شخصي (رقمي / تقليدي - غير طبي)** / Personal Bathroom Weight Scale (Non-Medical) — `CAT-19-C0005`): نوع منتج موحد | *مبرر الفصل:* Home body-weight scale (e.g., 180 kg tempered glass) distinct from kitchen scales (CAT-12), luggage scales (CAT-07), and clinical medical scales (EX-10).

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "master_product_grouping": "Group under one Master Product when Brand, Model Number, Product Type, Power Source, and Motor/Heating Technology are identical.",
  "allowed_variant_axes_by_product_type": [
    {
      "product_type_ids": [
        "PT-19-000001",
        "PT-19-000002",
        "PT-19-000003",
        "PT-19-000004",
        "PT-19-000005",
        "PT-19-000006",
        "PT-19-000008",
        "PT-19-000014",
        "PT-19-000016"
      ],
      "axes": [
        "ATTR-19-021 (Color)"
      ],
      "split_master_rule": "Different model numbers (e.g., Kemei KM-8501 vs KM-8540), different wattages (1800W vs 2200W), or corded vs cordless editions must be separate Master Products."
    },
    {
      "product_type_ids": [
        "PT-19-000007",
        "PT-19-000010",
        "PT-19-000015"
      ],
      "axes": [
        "ATTR-19-021 (Color)",
        "ATTR-19-023 (Pack Quantity)"
      ],
      "split_master_rule": "Razor handle kits vs standalone replacement blade packs must be separate Master Products."
    },
    {
      "product_type_ids": [
        "PT-19-000012",
        "PT-19-000013"
      ],
      "axes": [
        "ATTR-19-021 (Color)",
        "ATTR-19-019 (Bristle Firmness)",
        "ATTR-19-023 (Pack Quantity)"
      ],
      "split_master_rule": "Electric toothbrush handles and replacement brush-head refills are separate Master Products linked via Compatibility Engine."
    }
  ],
  "offer_layer_separation": "Price (ETB/USD), Warranty duration, Stock Quantity, Condition (New ONLY for skin/oral hygiene tools — see REG-19-004), and Merchant SKU reside strictly at the Merchant Offer layer."
}
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `consumable_hardware_head_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `blade_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `electrical_grid_compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **Strict Exclusion of Cosmetics, Toiletries & Consumable Chemicals (EX-04) and Pressurized Aerosols (EX-13)** ():  [`NEEDS_VERIFICATION`]
- **Strict Exclusion of Medical Diagnostic & Therapeutic Devices (EX-10)** ():  [`NEEDS_VERIFICATION`]
- **Ethiopia 220-240V / 50Hz Electrical & Lithium-Ion Battery Shipping Safety** ():  [`NEEDS_VERIFICATION`]
- **Hygiene & Condition Policy (New-Only Enforcement for Skin/Oral Contact Tools)** ():  [`NEEDS_VERIFICATION`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-19
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (255 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
