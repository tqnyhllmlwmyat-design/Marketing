# CAT-04 | الأجهزة المنزلية (Home Appliances) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-04` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** النوع، السعة، القدرة.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 6 فئة L2، 16 فئة L3 اختيارية، 21 نوع منتج (`PT`)، 37 خاصية فريدة، 327 ربط خاصية محلول، 8 وسمًا، 5 مجموعة، 14 كلمة مفتاحية، 6 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-04-C0001` (L2 ← `CAT-04`): **أجهزة التبريد والتجميد** / Refrigeration & Freezers — Domestic compressor- or thermoelectric-based food and beverage cooling and deep-freezing appliances.
- `CAT-04-S0001` (L3 ← `CAT-04-C0001`): **الثلاجات** / Refrigerators — Domestic refrigerators and fridge-freezer combinations across all door layouts.
- `CAT-04-S0002` (L3 ← `CAT-04-C0001`): **الفريزرات والمجمدات** / Freezers — Dedicated deep-freezing appliances including chest freezers and upright freezers.
- `CAT-04-C0002` (L2 ← `CAT-04`): **أجهزة الغسيل والتجفيف** / Laundry Appliances — Domestic electrical machines for washing, spinning, and drying garments and household textiles.
- `CAT-04-S0003` (L3 ← `CAT-04-C0002`): **غسالات الملابس وغسالات مع مجفف** / Washing Machines & Washer-Dryers — Automatic and semi-automatic domestic washing machines and combined washer-dryers.
- `CAT-04-S0004` (L3 ← `CAT-04-C0002`): **نشافات الملابس** / Tumble Dryers — Standalone electric clothes tumble dryers.
- `CAT-04-C0003` (L2 ← `CAT-04`): **أجهزة الطهي الكبيرة وغسالات الصحون** / Major Cooking & Dishwashing Appliances — Large freestanding and built-in domestic cooking ranges, ovens, hobs, and dishwashers.
- `CAT-04-S0005` (L3 ← `CAT-04-C0003`): **الأفران والمواقد الكبيرة** / Cookers, Ovens & Hobs — Freestanding floor cookers, built-in wall ovens, and built-in cooktops/hobs.
- `CAT-04-S0006` (L3 ← `CAT-04-C0003`): **غسالات الصحون** / Dishwashers — Freestanding, semi-integrated, fully-integrated, and countertop domestic dishwashers.
- `CAT-04-C0004` (L2 ← `CAT-04`): **أجهزة المطبخ الكهربائية الصغيرة** / Small Kitchen Electrical Appliances — Countertop and portable electrical appliances for cooking, baking injera, blending, grinding, boiling, and brewing.
- `CAT-04-S0007` (L3 ← `CAT-04-C0004`): **ميتاد إينجيرا الكهربائي والسخانات المحمولة** / Electric Injera Mitads & Portable Electric Stoves — Electric injera baking plates (mitads), single/double electric hot plates, and portable induction cooktops.
- `CAT-04-S0008` (L3 ← `CAT-04-C0004`): **الخلاطات ومحضرات الطعام** / Blenders, Mixers & Food Processors — Motorized kitchen food-prep appliances for blending, juicing, chopping, grinding, and mixing.
- `CAT-04-S0009` (L3 ← `CAT-04-C0004`): **الغلايات وصانعات القهوة** / Electric Kettles & Coffee Makers — Countertop electrical appliances for boiling water and brewing coffee or tea.
- `CAT-04-S0010` (L3 ← `CAT-04-C0004`): **الميكروويف والقلايات الهوائية والأفران الصغيرة** / Microwaves, Air Fryers & Countertop Ovens — Compact electrical countertop cooking and reheating appliances.
- `CAT-04-C0005` (L2 ← `CAT-04`): **أجهزة التكييف والتدفئة والتهوية** / Air Conditioning, Heating & Ventilation — Domestic electrical climate control, air circulation, air quality, and water heating appliances.
- `CAT-04-S0011` (L3 ← `CAT-04-C0005`): **مكيفات ومبردات الهواء** / Air Conditioners & Air Coolers — Compressor-based air conditioners (rated in BTU/h) and evaporative air coolers.
- `CAT-04-S0012` (L3 ← `CAT-04-C0005`): **المراوح ومنقيات الهواء** / Fans, Air Purifiers & Humidifiers — Domestic electric fans, air purifiers, and humidifiers (hardware units without liquid consumables).
- `CAT-04-S0013` (L3 ← `CAT-04-C0005`): **الدفايات وسخانات المياه الكهربائية** / Room Heaters & Electric Water Heaters — Electric space/room heaters and electric storage or instant water heaters (boilers).
- `CAT-04-C0006` (L2 ← `CAT-04`): **أجهزة التنظيف والكي ومبردات المياه** / Cleaning, Garment Care & Water Dispensers — Domestic electrical floor-cleaning appliances, garment ironing/steaming tools, and electric water dispensers.
- `CAT-04-S0014` (L3 ← `CAT-04-C0006`): **المكانس الكهربائية** / Vacuum Cleaners — Electric dry, wet-and-dry, drum, stick, handheld, and robotic floor vacuum cleaners.
- `CAT-04-S0015` (L3 ← `CAT-04-C0006`): **المكاوي وكاويات البخار** / Irons & Garment Steamers — Domestic electric dry irons, steam irons, steam stations, and upright/handheld garment steamers.
- `CAT-04-S0016` (L3 ← `CAT-04-C0006`): **مبردات وموزعات المياه الكهربائية** / Water Dispensers — Electric compressor or electronic cooling/heating freestanding and tabletop water dispensers.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-04-000001` (**ثلاجة منزلية** / Refrigerator — `CAT-04-S0001`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000002` (**فريزر / مجمد عميق** / Freezer — `CAT-04-S0002`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000003` (**غسالة ملابس** / Washing Machine — `CAT-04-S0003`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000004` (**نشافة ملابس** / Tumble Dryer — `CAT-04-S0004`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000005` (**فرن وبوتاجاز منزلي** / Freestanding Cooker & Built-In Oven — `CAT-04-S0005`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000006` (**موقد مسطح مدمج** / Built-In Hob / Cooktop — `CAT-04-S0005`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000007` (**غسالة صحون** / Dishwasher — `CAT-04-S0006`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000008` (**ميتاد إينجيرا كهربائي** / Electric Injera Mitad — `CAT-04-S0007`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000009` (**موقد كهربائي محمول** / Electric Hot Plate & Portable Induction Stove — `CAT-04-S0007`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000010` (**فرن ميكروويف** / Microwave Oven — `CAT-04-S0010`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000011` (**قلاية هوائية أو فرن طاولة كهربائي** / Air Fryer & Countertop Electric Oven — `CAT-04-S0010`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000012` (**خلاط أو عصارة أو محضر طعام كهربائي** / Blender, Juicer & Food Processor — `CAT-04-S0008`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000013` (**غلاية مياه كهربائية** / Electric Kettle — `CAT-04-S0009`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000014` (**صانعة قهوة كهربائية** / Electric Coffee Maker — `CAT-04-S0009`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000015` (**مكيف هواء** / Air Conditioner — `CAT-04-S0011`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000016` (**مروحة أو مبرد هواء كهربائي** / Electric Fan & Air Cooler — `CAT-04-S0012`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000017` (**دفاية كهربائية منزلية** / Electric Room Heater — `CAT-04-S0013`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000018` (**سخان مياه كهربائي** / Electric Water Heater (Boiler) — `CAT-04-S0013`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000019` (**مكنسة كهربائية** / Vacuum Cleaner — `CAT-04-S0014`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000020` (**مكواة ملابس أو كاوية بخار** / Electric Iron & Garment Steamer — `CAT-04-S0015`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-04-000021` (**مبرد وموزع مياه كهربائي** / Electric Water Dispenser — `CAT-04-S0016`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "allowed_variant_axes": [
    {
      "axis": "color_finish",
      "attribute_id": "ATTR-04-028",
      "rule": "Allowed when the manufacturer produces the exact same model family/spec in multiple finishes (e.g., Silver vs Matte Black vs White)."
    },
    {
      "axis": "plug_type",
      "attribute_id": "ATTR-04-009",
      "rule": "Allowed only when identical electrical 220-240V/50Hz hardware ships with different regional cord plugs (e.g., Type F vs Type C)."
    },
    {
      "axis": "mitad_baking_surface_diameter_cm",
      "attribute_id": "ATTR-04-023",
      "rule": "Allowed for locally manufactured electric mitads offered in diameter tiers (e.g., 45cm vs 50cm) under the same model line, provided power (W) is bound accurately per variant."
    }
  ],
  "separate_master_product_triggers": [
    "Different manufacturer model number (MPN) or capacity tier for branded major appliances (e.g., Hisense 9000 BTU vs 18000 BTU AC, or LG 330L vs 423L refrigerator must be distinct Master Products, not variants).",
    "Different loading/installation architecture (e.g., Front-Load vs Top-Load washer; Built-In vs Freestanding dishwasher).",
    "Different voltage standard (110V vs 220-240V — 110V-only appliances are rejected/blocked for Ethiopia)."
  ],
  "forbidden_variant_axes": [
    "Price, discount, stock quantity, merchant SKU, merchant location, warranty duration, and condition (New vs Used) — these belong strictly to the independent Merchant Offer layer per ADR-0006."
  ],
  "cartesian_guardrail": "Never auto-generate invalid color x diameter x plug combinations; only explicitly existing manufacturer or verified local SKUs may be instantiated."
}
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-04
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (712 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
