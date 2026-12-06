# CAT-12 | الأدوات المنزلية والمطبخ (Home & Kitchen) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-12` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** النوع، الخامة، السعة.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 7 فئة L2، 4 فئة L3 اختيارية، 18 نوع منتج (`PT`)، 8 خاصية فريدة، 132 ربط خاصية محلول، 6 وسمًا، 3 مجموعة، 14 كلمة مفتاحية، 7 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-12-C0001` (L2 ← `CAT-12`): **أواني الطهي والخبز غير الكهربائية** / Non-Electric Cookware & Bakeware — Manual, non-electric pots, frying pans, stovetop pressure cookers, baking trays, and traditional Ethiopian clay/metal cookware (Jebena, manual Mitad, Dist).
- `CAT-12-S0001` (L3 ← `CAT-12-C0001`): **أواني الطهي الإثيوبية التقليدية (جبنة ومطاد ودست)** / Traditional Ethiopian Cookware (Jebena, Manual Mitad & Dist) — Optional L3 subcategory dedicated to traditional Ethiopian non-electric clay and metal brewing/cooking vessels including clay Jebena, manual Injera Mitad, and clay/metal stew pots (Dist/Shekla).
- `CAT-12-S0002` (L3 ← `CAT-12-C0001`): **القدور والمقالي وقدور الضغط وصواني الخبز** / Pots, Pans, Stovetop Pressure Cookers & Bakeware — Optional L3 subcategory for modern non-electric pots, saucepans, ceramic/granite/stainless skillets, manual pressure cookers, and oven bakeware.
- `CAT-12-C0002` (L2 ← `CAT-12`): **أدوات المطبخ والسكاكين والتحضير** / Kitchen Utensils, Knives & Prep Tools — Manual food preparation tools including chef/steak knives, cutting boards, ladles, spatulas, whisks, graters, manual slicers, rolling pins, and mortar/pestle sets.
- `CAT-12-C0003` (L2 ← `CAT-12`): **حافظات الطعام والترمس وقوارير المياه** / Food Storage Containers, Lunch Boxes & Thermoses — Reusable food-grade storage containers, airtight jars, grain/rice dispensers, empty spice jars, oil dispenser bottles, lunch boxes, vacuum flasks, and insulated water bottles.
- `CAT-12-C0004` (L2 ← `CAT-12`): **أدوات المائدة والتقديم وأطقم القهوة** / Tableware, Dinnerware & Coffee Ceremony Sets — Dining plates, bowls, serving platters, drinking glasses, mugs, cutlery, non-electric teapots/French presses, and traditional Ethiopian Rekebot & Cini coffee ceremony sets.
- `CAT-12-S0003` (L3 ← `CAT-12-C0004`): **أطقم مراسم القهوة الإثيوبية (ريكيبوت وسيني)** / Ethiopian Coffee Ceremony Sets (Rekebot & Cini) — Optional L3 subcategory for traditional Ethiopian Rekebot serving stands (wood/metal/bronze), handleless porcelain/ceramic Cini cups, and matching sugar/incense dish sets (hardware only, no incense/coffee).
- `CAT-12-S0004` (L3 ← `CAT-12-C0004`): **الأطباق والزبديات والأكواب وأدوات المائدة** / Plates, Bowls, Glassware & Cutlery — Optional L3 subcategory for everyday and formal dinnerware plates, bowls, drinking glasses, mugs, serving trays, and flatware/cutlery.
- `CAT-12-C0005` (L2 ← `CAT-12`): **تنظيم المطبخ والمنزل** / Kitchen & Home Organization — Countertop and closet organization hardware including dish drainer racks, spice rack stands, pantry bins, laundry baskets, hangers, and wall hooks.
- `CAT-12-C0006` (L2 ← `CAT-12`): **أدوات التنظيف اليدوية غير الكهربائية** / Non-Electric Cleaning Tools — Manual household cleaning tools including brooms, dustpans, 360-degree spin mops, twist mops, squeegees, buckets, scrub brushes, and silicone dishwashing gloves.
- `CAT-12-C0007` (L2 ← `CAT-12`): **ديكور المنزل والساعات والإطارات والمرايا** / Home Decor, Vases, Clocks, Frames & Mirrors — Non-perishable decorative home accents including vases (empty), wall/table clocks, picture frames, decorative wall mirrors, and non-flammable candle holders.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-12-000001` (**قدر طهي أو طقم قدور** / Cooking Pot, Saucepan & Cookware Set — `CAT-12-S0002`): Non-electric stock pots, saucepans, casseroles, and multi-piece cookware sets. | *مبرر الفصل:* Requires capacity (L), piece count, lid material, and stovetop compatibility (gas/induction).
- `PT-12-000002` (**مقلاة أو ووك غير كهربائي** / Frying Pan, Skillet & Wok — `CAT-12-S0002`): Flat or sloped-side stovetop frying pans, ceramic/granite non-stick skillets, grill pans, and woks. | *مبرر الفصل:* Primarily sized by diameter (cm) and coating type (ceramic/granite/stainless/cast iron).
- `PT-12-000003` (**قدر ضغط يدوي (على الموقد)** / Manual Stovetop Pressure Cooker — `CAT-12-S0002`): Non-electric stovetop pressure cooker with mechanical safety release valve and silicone gasket. | *مبرر الفصل:* Requires pressure safety valve and capacity (L) specs; strictly distinct from electric pressure cookers (CAT-04).
- `PT-12-000004` (**صينية خبز أو قالب فرن** / Baking Tray, Loaf Pan & Bakeware — `CAT-12-S0002`): Oven-safe baking sheets, loaf pans, muffin tins, and roasting dishes. | *مبرر الفصل:* Requires max oven temperature rating and internal dimensions.
- `PT-12-000005` (**جبنة قهوة إثيوبية فخارية** / Traditional Ethiopian Clay Jebena — `CAT-12-S0001`): Traditional Ethiopian handcrafted clay coffee brewing pot with spherical base, narrow neck, and spout/handle. | *مبرر الفصل:* Requires cup-serving capacity, firing/clay finish, lead-free food-contact safety, and fragile packaging metadata.
- `PT-12-000006` (**مطاد يدوي أو دست تقليدي إثيوبي** / Manual Mitad & Traditional Dist Pot — `CAT-12-S0001`): Non-electric clay or cast-iron Injera griddle (Mitad), woven/clay lid (Akambalo), and traditional clay stew pot (Shekla Dist). | *مبرر الفصل:* Requires diameter (cm) and direct-flame/charcoal compatibility; strictly excludes electric Mitads (CAT-04).
- `PT-12-000007` (**سكين مطبخ أو طقم سكاكين** / Kitchen Knife & Knife Set — `CAT-12-C0002`): Chef knives, paring knives, cleavers, steak knives, and kitchen knife block sets. | *مبرر الفصل:* Requires blade material (stainless/high-carbon), blade length (cm), and sharp-item shipping safety.
- `PT-12-000008` (**أدوات تحضير وملاعق ومبشرات يدوية** / Manual Kitchen Utensils & Prep Tools — `CAT-12-C0002`): Manual cooking utensils (spatulas, ladles, whisks, tongs), vegetable slicers, cutting boards, and rolling pins. | *مبرر الفصل:* Requires heat resistance (silicone/wood/steel) and food-grade material verification.
- `PT-12-000009` (**حافظة طعام أو علبة بهارات أو موزع حبوب** / Food Storage Container, Spice Jar & Grain Dispenser — `CAT-12-C0003`): Empty airtight food storage boxes, rotating rice/grain barrels, spice jar sets, and oil dispenser bottles. | *مبرر الفصل:* Requires capacity (ml/L), airtight seal type, BPA-free status, and empty-only food exclusion check.
- `PT-12-000010` (**ترمس حافظ للحرارة أو قارورة مياه معزولة** / Vacuum Flask, Thermos & Insulated Bottle — `CAT-12-C0003`): Double-wall vacuum-insulated flasks, coffee thermoses, insulated travel mugs/tumblers, and reusable water bottles. | *مبرر الفصل:* Requires volume capacity (ml/L), thermal retention hours, and stainless steel grade (304/316).
- `PT-12-000011` (**صندوق غداء أو حافظة وجبات** / Lunch Box & Meal Carrier — `CAT-12-C0003`): Non-electric compartmentalized lunch boxes, bento boxes, and multi-tier stainless steel tiffin carriers. | *مبرر الفصل:* Requires compartment count, leakproof rating, microwave-safe status, and capacity (ml).
- `PT-12-000012` (**طقم سفرة أو أطباق وزبديات** / Dinnerware Set, Plates & Bowls — `CAT-12-S0004`): Porcelain, ceramic, stoneware, glass, or stainless steel dining plates, soup bowls, and complete dinnerware sets. | *مبرر الفصل:* Requires piece count, material food-contact safety (lead-free glaze, melamine heat warning), and dishwasher/microwave safety.
- `PT-12-000013` (**أكواب وكاسات وصواني تقديم وأدوات مائدة** / Cups, Mugs, Glassware, Trays & Cutlery — `CAT-12-S0004`): Drinking glasses, heat-resistant glass/ceramic mugs, serving trays, flatware cutlery sets, and manual French presses/kettles. | *مبرر الفصل:* Requires liquid capacity (ml), piece count, and heat-resistance rating.
- `PT-12-000014` (**طقم ريكيبوت وفناجين سيني للقهوة الإثيوبية** / Ethiopian Coffee Ceremony Rekebot & Cini Set — `CAT-12-S0003`): Traditional Ethiopian Rekebot serving stand and matching handleless Cini coffee cup sets (physical tableware only). | *مبرر الفصل:* Requires cup-holder capacity (e.g., 6-8 or 12 cups), Rekebot dimensions (cm), and stand material (wood/bronze/metal).
- `PT-12-000015` (**رف تجفيف أطباق أو منظم مطبخ ومنزل** / Dish Drainer Rack, Spice Stand & Home Organizer — `CAT-12-C0005`): Multi-tier dish drying racks, countertop spice stands, under-sink organizers, laundry baskets, and wall hooks. | *مبرر الفصل:* Requires tier count, dimensions, mounting style (countertop/wall-mount), and load capacity.
- `PT-12-000016` (**مكنسة يدوية وجاروف وحامل مكانس** / Manual Broom, Dustpan & Wall Holder — `CAT-12-C0006`): Manual floor brooms, rotating broom-and-dustpan combos, and wall-mounted broom/mop holders. | *مبرر الفصل:* Requires handle length, bristle material, and mechanical-only verification.
- `PT-12-000017` (**ممسحة أرضيات يدوية ودلو عصر وممسحة زجاج** / Spin Mop, Twist Mop, Squeegee & Cleaning Bucket — `CAT-12-C0006`): 360-degree spin mops with wringer buckets, self-wringing microfiber twist mops, PVA sponge mops, and squeegees. | *مبرر الفصل:* Requires wringing mechanism, bucket capacity (L), and microfiber pad refill compatibility.
- `PT-12-000018` (**تحفة ديكور أو مزهرية أو ساعة حائط أو إطار أو مرآة** / Home Decor Vase, Clock, Picture Frame & Mirror — `CAT-12-C0007`): Empty decorative vases, analog/digital wall or desk clocks, photo frames, and decorative mirrors. | *مبرر الفصل:* Non-food-contact decorative items requiring dimensions, mounting type, and fragile-glass shipping flags.

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "principles": [
    "Buyable variant axes within a single master product are limited to Capacity (L/ml or Cini cup count), Diameter (cm), Piece Count, Tier Count, and Color.",
    "Never auto-generate Cartesian products across incompatible sizes and colors; instantiate only merchant/OEM-verified SKUs.",
    "Single-variant exact matching applies: filtering Capacity=1.5L AND Color=Black must match a single variant carrying both values."
  ],
  "allowed_variant_axes_by_family": [
    {
      "family": "Cookware & Bakeware (PT-12-000001..000006)",
      "axes": [
        "ATTR-12-003 (Capacity)",
        "ATTR-12-007 (Diameter)",
        "ATTR-12-008 (Piece Count)",
        "ATTR-12-009 (Cini Cup Capacity)",
        "ATTR-12-021 (Color)"
      ]
    },
    {
      "family": "Food Storage & Thermoses (PT-12-000009..000011)",
      "axes": [
        "ATTR-12-003 (Capacity)",
        "ATTR-12-008 (Piece Count)",
        "ATTR-12-021 (Color)"
      ]
    },
    {
      "family": "Tableware & Coffee Ceremony (PT-12-000012..000014)",
      "axes": [
        "ATTR-12-008 (Piece Count)",
        "ATTR-12-009 (Cini Cup Capacity)",
        "ATTR-12-021 (Color)"
      ]
    },
    {
      "family": "Organizers, Cleaning & Decor (PT-12-000015..000018)",
      "axes": [
        "ATTR-12-017 (Tiers)",
        "ATTR-12-021 (Color)"
      ]
    }
  ],
  "separate_master_product_triggers": [
    "Different primary material (e.g., Stainless Steel Pot vs Ceramic Pot vs Clay Dist).",
    "Manual/stovetop vs electric version (electric version routes to CAT-04).",
    "Different cleaning mechanism (360° Spin Mop vs Twist Mop)."
  ]
}
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `COOKWARE_TO_STOVETOP`: ['PT-12-000001', 'PT-12-000002', 'PT-12-000003', 'PT-12-000005', 'PT-12-000006'] → STOVETOP_HEAT_SOURCE (حقول المطابقة: ['ATTR-12-005 (Heat Source Compatibility)', 'ferromagnetic_base_for_induction']; المجهول: لا يعرض كمتوافق)
- `VESSEL_TO_MICROWAVE_OVEN`: ['PT-12-000009', 'PT-12-000011', 'PT-12-000012', 'PT-12-000013'] → MICROWAVE_HEATING (حقول المطابقة: ['ATTR-12-011 (Microwave Safe)', 'ATTR-12-002 (Material)']; المجهول: لا يعرض كمتوافق)
- `PRESSURE_COOKER_GASKET_REPLACEMENT`: PT-12-000003 → PT-12-000003 (حقول المطابقة: ['ATTR-12-007 (Lid Diameter cm)', 'brand_and_model_series']; المجهول: لا يعرض كمتوافق)
- `MOP_REFILL_HEAD_TO_HANDLE`: PT-12-000017 → PT-12-000017 (حقول المطابقة: ['ATTR-12-018 (Wringing Mechanism)', 'head_plate_diameter_cm']; المجهول: لا يعرض كمتوافق)
- `CINI_CUPS_TO_REKEBOT`: PT-12-000014 → PT-12-000014 (حقول المطابقة: ['ATTR-12-009 (Cup Capacity)', 'ATTR-12-020 (Rekebot Tray Dimensions)']; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`CONDITIONAL_FOOD_SAFETY_AND_FRAGILE`]
- **** ():  [`CONDITIONAL_PACKAGING_SAFETY`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-12
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (254 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
