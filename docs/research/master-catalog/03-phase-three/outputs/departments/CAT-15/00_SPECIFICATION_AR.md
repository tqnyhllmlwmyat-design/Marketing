# CAT-15 | الرياضة واللياقة البدنية (Sports & Fitness) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-15` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** نوع الرياضة، المقاس، الاستخدام.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 7 فئة L2، 4 فئة L3 اختيارية، 17 نوع منتج (`PT`)، 33 خاصية فريدة، 275 ربط خاصية محلول، 4 وسمًا، 3 مجموعة، 12 كلمة مفتاحية، 7 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-15-C0001` (L2 ← `CAT-15`): **معدات القوة وبناء الأجسام** / Home Gym & Strength Training — Free weights, weight benches, pull-up bars, resistance bands, and home/commercial strength hardware.
- `CAT-15-S0001` (L3 ← `CAT-15-C0001`): **الأثقال والدمبل والبارات** / Dumbbells, Barbells & Kettlebells — Fixed and adjustable dumbbells, Olympic/standard barbells, weight plates, and kettlebells.
- `CAT-15-S0002` (L3 ← `CAT-15-C0001`): **بنشات التمرين وعقل السحب والأحزمة** / Weight Benches, Pull-Up Bars & Resistance Bands — Adjustable/flat weight benches, power racks, doorway/wall pull-up bars, and resistance training bands.
- `CAT-15-C0002` (L2 ← `CAT-15`): **أجهزة الكارديو واللياقة الهوائية** / Cardio Machines & Conditioning — Motorized and manual treadmills, stationary exercise bikes, cross trainers, and conditioning jump ropes.
- `CAT-15-C0003` (L2 ← `CAT-15`): **اليوغا والبيلاتس والتمدد** / Yoga, Pilates & Mobility — Yoga mats, pilates blocks, foam rollers, stability balls, and stretching straps.
- `CAT-15-C0004` (L2 ← `CAT-15`): **الرياضات الجماعية والكرات** / Team Sports — Regulation footballs (soccer), basketballs, volleyballs, goal/court nets, ball pumps, cones, and non-medical shin guards.
- `CAT-15-C0005` (L2 ← `CAT-15`): **رياضات المضرب** / Racket Sports — Tennis, badminton, and table tennis rackets/paddles, balls, shuttlecocks, and court nets.
- `CAT-15-C0006` (L2 ← `CAT-15`): **الدراجات الهوائية وملحقاتها** / Cycling — Non-motorized mountain, road, hybrid, and youth bicycles, EN 1078 cycling helmets, bike pumps, locks, and bicycle lights.
- `CAT-15-C0007` (L2 ← `CAT-15`): **التخييم والرحلات والمشي الجبلي** / Outdoor, Camping & Hiking — Non-hazardous outdoor gear: camping tents, sleeping bags, sleeping mats, trekking poles, and sports hydration bottles. Strictly excludes pressurized gas canisters and airguns (EX-13).
- `CAT-15-S0003` (L3 ← `CAT-15-C0007`): **خيام التخييم وأكياس النوم** / Tents & Sleeping Bags — Automatic pop-up and pole-frame camping tents, outdoor sleeping bags, and insulated camping mats.
- `CAT-15-S0004` (L3 ← `CAT-15-C0007`): **عصي المشي وقوارير الترطيب الرياضي** / Trekking Poles & Sports Hydration — Telescopic hiking/trekking poles, BPA-free sports squeeze/insulated hydration bottles, and hydration bladders.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-15-000001` (**دمبل وأوزان حرة** / Dumbbell & Dumbbell Set — `CAT-15-S0001`): Fixed-weight hex/neoprene dumbbells or adjustable spinlock/selectorized dumbbell sets. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000002` (**بار أوزان وأقراص حديد** / Barbell & Weight Plates — `CAT-15-S0001`): Straight or EZ-curl barbells (25mm/28mm standard or 50mm Olympic sleeve) and compatible weight plates. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000003` (**كيتل بيل** / Kettlebell — `CAT-15-S0001`): Cast-iron, vinyl-coated, or competition steel kettlebell with offset handle for ballistic strength training. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000004` (**بنش تمرين أوزان** / Weight Bench — `CAT-15-S0002`): Flat, incline, decline, or multi-adjustable strength training bench rated under ISO 20957-4. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000005` (**عقلة سحب وحبال مقاومة** / Pull-Up Bar & Resistance Band — `CAT-15-S0002`): Doorway/wall-mounted pull-up bars (requiring max user load kg) and latex/fabric resistance bands (requiring tension kg rating). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000006` (**جهاز مشي كهربائي / يدوي (تريدميل)** / Treadmill — `CAT-15-C0002`): Motorized or manual running/walking treadmill rated under ISO 20957-6 with explicit machine net weight vs max user weight capacity, motor HP, and 220-240V/50Hz Ethiopia mains spec. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000007` (**دراجة تمرين ثابتة وأوربتراك** / Exercise Bike & Cross Trainer — `CAT-15-C0002`): Stationary upright, recumbent, spin bikes, and elliptical cross trainers rated under ISO 20957-5/-9. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000008` (**حبل قفز رياضي** / Jump Rope / Speed Rope — `CAT-15-C0002`): Weighted, beaded, or bearing speed jump rope for cardio conditioning. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000009` (**بساط يوغا وبيلاتس ومكعبات تمرين** / Yoga Mat & Pilates Block — `CAT-15-C0003`): Non-slip EVA, TPE, cork, or rubber yoga/exercise mats (e.g., 4mm–10mm thickness) and yoga/pilates support blocks. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000010` (**كرات الرياضات الجماعية (قدم / سلة / طائرة)** / Team Sports Ball (Football, Basketball, Volleyball) — `CAT-15-C0004`): Regulation and training balls sized by official ball size (Size 3/4/5 football, Size 5/6/7 basketball, Size 5 volleyball). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000011` (**شباك رياضية ومضخات كرات وأدوات تدريب** / Sports Nets, Ball Pumps & Training Cones — `CAT-15-C0004`): Football goal nets, basketball hoops/nets, volleyball nets, hand ball pumps with inflation needles, agility ladders, and cones. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000012` (**مضرب وكرات التنس والريشة وتنس الطاولة** / Racket, Paddle & Shuttlecock Set — `CAT-15-C0005`): Tennis rackets, badminton rackets/nets/shuttlecocks, and table tennis paddles/balls. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000013` (**دراجة هوائية** / Bicycle (Mountain, Road, Hybrid, Youth) — `CAT-15-C0006`): Human-powered pedal bicycle sized by wheel diameter (inches) and frame size, with separate bike net weight and max rider load kg. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000014` (**خوذة ومضخة وإضاءة دراجة** / Cycling Helmet, Bike Pump & Bike Light — `CAT-15-C0006`): EN 1078 / CPSC certified cycling helmets (sized by head circumference cm), Presta/Schrader bike pumps, anti-theft locks, and rechargeable/battery bike lights. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000015` (**خيمة تخييم** / Camping Tent — `CAT-15-S0003`): Portable manual-pole or automatic pop-up camping tent sized by person capacity (1P, 2P, 4P, 6P) and waterproof hydrostatic head rating. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000016` (**كيس نوم وبساط تخييم** / Sleeping Bag & Camping Mat — `CAT-15-S0003`): Insulated outdoor sleeping bags (rated by comfort temperature °C and length cm) and portable roll/inflatable camping sleeping pads. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-15-000017` (**عصي المشي الجبلي وقوارير الترطيب الرياضي** / Trekking Pole & Sports Hydration Bottle — `CAT-15-S0004`): Collapsible aluminum/carbon trekking poles and reusable sports hydration bottles/bladders (capacity in mL/L). Excludes beverage/energy drinks (EX-01). | *مبرر الفصل:* خصائص ومتغيرات مستقلة

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "purchasable_variant_axes": [
    {
      "axis": "equipment_size",
      "attribute_id": "ATTR-15-002",
      "rule": "Primary purchasable axis for free weights (5 kg / 10 kg / 15 kg), ball sizes (Size 4 / Size 5), helmet sizes (S/M/L head cm), tent capacities (2P / 4P), or bike wheel sizes."
    },
    {
      "axis": "color_family",
      "attribute_id": "ATTR-15-004",
      "rule": "Secondary purchasable axis only when identical hardware is offered in multiple colorways (yoga mats, helmets, bottles, tents)."
    },
    {
      "axis": "mat_thickness_mm",
      "attribute_id": "ATTR-15-017",
      "rule": "Purchasable axis for yoga/pilates mats offered in distinct cushion thicknesses (4 mm vs 6 mm vs 8 mm)."
    }
  ],
  "anti_cartesian_product_enforcement": {
    "rule": "Never auto-generate full Weight/Size × Color Cartesian products; register explicit valid SKU combinations only.",
    "example": "A neoprene dumbbell line where 2 kg is pink, 5 kg is blue, and 10 kg is black must only instantiate those 3 valid tuples—never 9 phantom combinations."
  },
  "separate_master_product_triggers": [
    "Different motor HP or ISO 20957 class (Home 3.5 HP treadmill vs Commercial 4.0 HP treadmill -> separate master products).",
    "Single dumbbell vs Pair/Set of dumbbells with different piece_count_in_pack -> separate master products.",
    "Different barbell sleeve diameter (28 mm Standard vs 50 mm Olympic -> separate master products).",
    "Manual vs Motorized treadmill -> separate master products."
  ],
  "source_ids": [
    "SRC-15-002",
    "SRC-15-004",
    "SRC-15-005"
  ]
}
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- راجع `../../common/compatibility_rules.json`.

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **Strict Platform Exclusions (EX-01, EX-03, EX-10, EX-12, EX-13)** ():  [`APPROVED_BASELINE`]
- **Stationary Fitness Equipment Safety (ISO 20957 Series)** ():  [`VERIFIED_EVIDENCE`]
- **Bicycle Helmet Impact Safety (EN 1078 / CPSC)** ():  [`VERIFIED_EVIDENCE`]
- **Ethiopian Electrical & Import Standards (ESA / ECAE)** ():  [`VERIFIED_EVIDENCE`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-15
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (420 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
