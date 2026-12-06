# CAT-07 | الحقائب ومستلزمات السفر (Bags & Luggage) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-07` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** النوع، الحجم، اللون.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 7 فئة L2، 10 فئة L3 اختيارية، 16 نوع منتج (`PT`)، 32 خاصية فريدة، 262 ربط خاصية محلول، 7 وسمًا، 4 مجموعة، 14 كلمة مفتاحية، 6 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-07-C0001` (L2 ← `CAT-07`): **حقائب السفر والترولي** / Suitcases & Luggage — Wheeled and structured suitcases designed for air, rail, and road travel, including cabin, checked, and multi-piece sets.
- `CAT-07-S0001` (L3 ← `CAT-07-C0001`): **حقائب مقصورة الطائرة (كاري أون)** / Carry-On & Cabin Suitcases — Compact suitcases (typically 18–22 inches / 50–56 cm) engineered to meet airline overhead cabin allowances such as Ethiopian Airlines 55x40x23 cm.
- `CAT-07-S0002` (L3 ← `CAT-07-C0001`): **حقائب الشحن المتوسطة والكبيرة** / Checked Suitcases (Medium & Large) — Medium, Large, and XL suitcases (typically 24–32 inches / 65–81 cm, 60–125+ L) intended for aircraft hold check-in (e.g., 23 kg / 30–32 kg).
- `CAT-07-S0003` (L3 ← `CAT-07-C0001`): **أطقم حقائب السفر** / Luggage Sets — Coordinated multi-piece suitcase sets (commonly 2-piece, 3-piece, or 4-piece nesting sets) sold as a single trade unit.
- `CAT-07-C0002` (L2 ← `CAT-07`): **حقائب الظهر** / Backpacks — Dual-strap shoulder-carried packs for commuting, laptop protection, travel, and everyday or student use (excluding technical alpine/hydration packs in CAT-15).
- `CAT-07-S0004` (L3 ← `CAT-07-C0002`): **حقائب ظهر للابتوب والعمل** / Laptop & Commuter Backpacks — Structured backpacks featuring a dedicated padded laptop compartment (13–17.3 in), commuter organization, and optional anti-theft zippers or USB passthrough.
- `CAT-07-S0005` (L3 ← `CAT-07-C0002`): **حقائب ظهر للسفر** / Travel & Carry-On Backpacks — High-capacity (30–50 L) clamshell or convertible cabin backpacks with stowable straps, compression straps, and luggage pass-through sleeves.
- `CAT-07-S0006` (L3 ← `CAT-07-C0002`): **حقائب ظهر يومية ومدرسية** / Everyday & School Backpacks — General-purpose daypacks and student backpacks for books, notebooks, and daily essentials without specialized technical mountaineering frames.
- `CAT-07-C0003` (L2 ← `CAT-07`): **الحقائب اليدوية واليومية** / Handbags, Totes & Crossbody Bags — Everyday personal carry bags including handbags, shoulder bags, totes, shoppers, crossbody bags, slings, and waist packs.
- `CAT-07-S0007` (L3 ← `CAT-07-C0003`): **حقائب يد وكتف وتوت** / Handbags, Shoulder & Tote Bags — Top-handle handbags, shoulder bags, structured work totes, and reusable canvas/leather shopper totes.
- `CAT-07-S0008` (L3 ← `CAT-07-C0003`): **حقائب كروس وسلينج وخصر** / Crossbody, Sling & Waist Bags — Hands-free chest/front sling bags, crossbody bags, and waist/fanny packs for urban commuting and travel.
- `CAT-07-C0004` (L2 ← `CAT-07`): **حقائب الأعمال واللابتوب** / Briefcases & Business Bags — Formal briefcases, attaché cases, and side-carry messenger laptop bags designed for office documents and laptops.
- `CAT-07-C0005` (L2 ← `CAT-07`): **حقائب الدافل والسفر المرنة** / Duffle, Weekender & Travel-Gym Bags — Soft-sided cylindrical or rectangular duffle bags, foldable high-capacity travel bags, wheeled duffles, and general travel-gym bags.
- `CAT-07-C0006` (L2 ← `CAT-07`): **منظمات السفر وحقائب المستلزمات الفارغة** / Travel Organizers & Empty Toiletry/Garment Bags — Interior packing organizers, empty toiletry/dopp kits (strictly no liquids/cosmetics), garment carriers, and travel document/passport organizers.
- `CAT-07-S0009` (L3 ← `CAT-07-C0006`): **مكعبات التنظيم وحقائب مستلزمات السفر الفارغة** / Packing Cubes & Empty Toiletry Bags — Compression packing cubes, shoe/laundry travel pouches, electronics cable pouches, and empty toiletry/vanity cases.
- `CAT-07-S0010` (L3 ← `CAT-07-C0006`): **حقائب البدلات وحافظات جواز السفر** / Garment Bags & Travel Document Organizers — Foldable suit/dress garment bags and dedicated travel passport, boarding-pass, and RFID travel document wallets.
- `CAT-07-C0007` (L2 ← `CAT-07`): **ملحقات وإكسسوارات حقائب السفر** / Luggage Accessories & Security — Standalone TSA/combination luggage padlocks, luggage identification tags, security straps, protective suitcase covers, and handheld luggage scales.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-07-000001` (**حقيبة سفر كابين صلبة** / Hard-Shell Carry-On Suitcase — `CAT-07-S0001`): نوع منتج موحد | *مبرر الفصل:* Distinct shell materials (Polycarbonate/Polypropylene/ABS/Curv/Aluminum), airline cabin dimension compliance (<=55x40x23 cm), and TSA lock requirements compared to soft-shell or checked luggage.
- `PT-07-000002` (**حقيبة سفر كابين قماشية** / Soft-Shell Carry-On Suitcase — `CAT-07-S0001`): نوع منتج موحد | *مبرر الفصل:* Fabric/denier construction (Polyester/Ballistic Nylon), exterior quick-access pockets, and soft expansion gussets requiring distinct care and water-resistance attributes.
- `PT-07-000003` (**حقيبة شحن صلبة** / Hard-Shell Checked Suitcase — `CAT-07-S0002`): نوع منتج موحد | *مبرر الفصل:* Medium/Large/XL checked dimensions (24–32 in, 65–125 L), impact resistance, and 23–32 kg load suitability.
- `PT-07-000004` (**حقيبة شحن قماشية** / Soft-Shell Checked Suitcase — `CAT-07-S0002`): نوع منتج موحد | *مبرر الفصل:* High-capacity soft-sided checked suitcases (including 23 kg and 30 kg canvas/polyester models widely traded on Jiji Ethiopia).
- `PT-07-000005` (**طقم حقائب سفر متعدد القطع** / Multi-Piece Luggage Set — `CAT-07-S0003`): نوع منتج موحد | *مبرر الفصل:* Requires piece_count (2, 3, or 4 pieces) and composite size breakdown (e.g., 20" + 24" + 28") rather than single-unit dimensions.
- `PT-07-000006` (**حقيبة ظهر للابتوب والعمل** / Laptop & Commuter Backpack — `CAT-07-S0004`): نوع منتج موحد | *مبرر الفصل:* Requires mandatory max_laptop_size_inch compatibility (e.g., 14", 15.6", 17.3") and optional anti-theft/USB-passthrough disclosures.
- `PT-07-000007` (**حقيبة ظهر للسفر والمقصورة** / Travel & Cabin Backpack — `CAT-07-S0005`): نوع منتج موحد | *مبرر الفصل:* Combines high liter capacity (30–50 L), clamshell opening, and airline cabin dimension compliance.
- `PT-07-000008` (**حقيبة ظهر يومية ومدرسية** / Everyday & School Backpack — `CAT-07-S0006`): نوع منتج موحد | *مبرر الفصل:* General daypacks and student backpacks without mandatory laptop-fitment or airline-cabin specs.
- `PT-07-000009` (**حقيبة يد وكتف** / Handbag & Shoulder Bag — `CAT-07-S0007`): نوع منتج موحد | *مبرر الفصل:* Structured personal carry bags (including Ethiopian genuine leather handbags) driven by outer material, closure type, strap drop, and color variants.
- `PT-07-000010` (**حقيبة توت وتسوق** / Tote & Shopper Bag — `CAT-07-S0007`): نوع منتج موحد | *مبرر الفصل:* Open-top or zip-top wide-mouth carryalls (canvas, leather, suede, foldable shopper totes); explicitly separated from insulated lunch totes (CAT-12) and diaper totes (CAT-17).
- `PT-07-000011` (**حقيبة كروس وسلينج وخصر** / Crossbody, Sling & Waist Bag — `CAT-07-S0008`): نوع منتج موحد | *مبرر الفصل:* Compact hands-free bags (crossbody, chest/front sling bags with combination locks, fanny packs) with distinct strap and anti-theft specs.
- `PT-07-000012` (**حقيبة أعمال ومسنجر للابتوب** / Briefcase & Messenger Laptop Bag — `CAT-07-C0004`): نوع منتج موحد | *مبرر الفصل:* Horizontal side-carry or top-handle business bags requiring laptop-size compatibility and document organization.
- `PT-07-000013` (**حقيبة دافل سفر وويكند** / Travel Duffle & Weekender Bag — `CAT-07-C0005`): نوع منتج موحد | *مبرر الفصل:* Soft-sided duffles (including 20–24" foldable high-capacity travel duffles, wheeled duffles, and travel-gym bags heavily listed on Jiji Ethiopia).
- `PT-07-000014` (**مكعبات تنظيم السفر ومنظمات الحقائب** / Packing Cube Set & Travel Organizer — `CAT-07-S0009`): نوع منتج موحد | *مبرر الفصل:* Modular interior organizers (compression cubes, shoe bags, tech-cable organizers) requiring piece_count and foldable/mesh material attributes.
- `PT-07-000015` (**حقيبة مستلزمات سفر فارغة أو حقيبة بدلات أو حافظة جواز سفر** / Empty Toiletry Bag, Garment Bag & Passport Organizer — `CAT-07-S0010`): نوع منتج موحد | *مبرر الفصل:* Specialized travel containers requiring empty-only compliance check (no EX-04 liquids/cosmetics) and optional RFID-blocking for passport wallets.
- `PT-07-000016` (**قفل حقائب أو بطاقة تعريف أو حزام أو غطاء حماية** / Luggage Lock, Tag, Strap & Protective Cover — `CAT-07-C0007`): نوع منتج موحد | *مبرر الفصل:* Non-container travel accessories requiring lock_type (TSA002/TSA007/non-TSA) or suitcase-size fitment compatibility.

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "allowed_variant_axes": [
    {
      "attribute_id": "ATTR-07-003",
      "axis": "color",
      "applies_to": "ALL_CAT_07",
      "rule": "Primary visual purchase option; exact colorway name preserved while mapped to central color dictionary."
    },
    {
      "attribute_id": "ATTR-07-002",
      "axis": "size_class",
      "applies_to": [
        "PT-07-000001",
        "PT-07-000002",
        "PT-07-000003",
        "PT-07-000004",
        "PT-07-000013",
        "PT-07-000016"
      ],
      "rule": "Allowed when the same model line is offered in multiple sizes (e.g., 20\" Cabin vs 24\" Medium vs 28\" Large); each size variant carries its own height_cm, width_cm, depth_cm, capacity_liters, and empty_weight_kg."
    },
    {
      "attribute_id": "ATTR-07-025",
      "axis": "piece_count",
      "applies_to": [
        "PT-07-000005",
        "PT-07-000014",
        "PT-07-000016"
      ],
      "rule": "Allowed when identical set style is sold as 2-piece vs 3-piece luggage sets or 4-piece vs 6-piece packing cubes."
    }
  ],
  "split_to_new_master_product_if": [
    "Shell construction changes (Hard-Shell vs Soft-Shell).",
    "Product type changes (e.g., Carry-On Suitcase vs Travel Backpack of the same brand collection).",
    "Smart electronics/battery hardware differs (standard suitcase vs smart-battery suitcase).",
    "Outer material changes fundamentally (e.g., Canvas vs Genuine Leather)."
  ],
  "cartesian_guardrail": "Never auto-generate Color x Size matrices; instantiate only combinations verified from manufacturer specs or active merchant offers.",
  "offer_layer_separation": "Price (ETB/USD), stock quantity, merchant SKU, item condition (New/Used), city/region, and merchant warranty belong exclusively to the Offer layer—never encoded as variants."
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `airline_cabin_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `device_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `accessory_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-07
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (471 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
