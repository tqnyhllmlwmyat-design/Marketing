# CAT-14 | السيارات وملحقاتها (Automotive) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-14` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** ماركة السيارة، الموديل، سنة الصنع.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 5 فئة L2، 11 فئة L3 اختيارية، 18 نوع منتج (`PT`)، 35 خاصية فريدة، 294 ربط خاصية محلول، 5 وسمًا، 4 مجموعة، 14 كلمة مفتاحية، 7 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-14-C0001` (L2 ← `CAT-14`): **قطع غيار السيارات** / Vehicle Spare Parts — Dry mechanical, braking, filtration, ignition, lighting, wiper, mirror, and exterior body replacement parts for vehicles.
- `CAT-14-S0001` (L3 ← `CAT-14-C0001`): **أنظمة الفرامل** / Brakes & Friction Parts — Brake pads, brake shoes, and brake discs/rotors.
- `CAT-14-S0002` (L3 ← `CAT-14-C0001`): **الفلاتر الجافة وشمعات الإشعال والسيور** / Filters, Ignition & Belts — Dry engine air filters, spin-on/cartridge oil filters, cabin air filters, spark plugs, ignition coils, and serpentine/timing belts.
- `CAT-14-S0003` (L3 ← `CAT-14-C0001`): **المصابيح والإنارة والمساحات** / Lighting, Bulbs & Wipers — Headlight assemblies, tail lamps, fog lights, automotive LED/halogen bulbs, and windshield wiper blades.
- `CAT-14-S0004` (L3 ← `CAT-14-C0001`): **قطع الهيكل والمرايا** / Body Parts & Mirrors — Side mirrors, bumpers, fenders, hoods, grilles, door handles, and dry cooling/clutch mechanical hardware.
- `CAT-14-C0002` (L2 ← `CAT-14`): **الإطارات والجنوط** / Tires & Wheels — Pneumatic vehicle tires and steel/alloy wheel rims.
- `CAT-14-S0005` (L3 ← `CAT-14-C0002`): **إطارات السيارات والدراجات** / Vehicle & Motorcycle Tires — ISO-metric sized tires specified by width, aspect ratio, rim diameter, load index, and speed rating.
- `CAT-14-S0006` (L3 ← `CAT-14-C0002`): **الجنوط والويلات** / Wheel Rims — Aluminum alloy and steel wheel rims specified by diameter, width, PCD bolt pattern, center bore, and offset (ET).
- `CAT-14-C0003` (L2 ← `CAT-14`): **إلكترونيات السيارات وأجهزة التشخيص** / Car Electronics & Diagnostics — In-vehicle 12V/24V electronic entertainment, safety camera, diagnostic, GPS hardware, and tire-inflation devices.
- `CAT-14-S0007` (L3 ← `CAT-14-C0003`): **شاشات ومسجلات السيارات** / Car Stereos & Multimedia Players — Single-DIN, Double-DIN, and vehicle-specific Android/CarPlay head units and car speakers.
- `CAT-14-S0008` (L3 ← `CAT-14-C0003`): **كاميرات السيارات (داش كام والرجوع للخلف)** / Dashcams & Backup Cameras — Front, dual, and 3-channel dashboard DVR cameras and rear-view parking cameras.
- `CAT-14-S0009` (L3 ← `CAT-14-C0003`): **أجهزة فحص الأعطال ومنفاخ الإطارات** / OBD-II Scanners, Tire Inflators & EV/Car Chargers — OBD-II diagnostic code readers, 12V portable air compressors/tire inflators, and portable EV/12V vehicle chargers (hardware only).
- `CAT-14-C0004` (L2 ← `CAT-14`): **ملحقات السيارة الداخلية والخارجية** / Interior & Exterior Accessories — Non-chemical interior protection, comfort, exterior protection, and roof/cargo carrying accessories.
- `CAT-14-S0010` (L3 ← `CAT-14-C0004`): **الملحقات الداخلية** / Interior Accessories — Vehicle-specific and universal seat covers, rubber/3D floor mats, steering wheel covers, sunshades, and seat organizers.
- `CAT-14-S0011` (L3 ← `CAT-14-C0004`): **الملحقات الخارجية وحوامل الأمتعة** / Exterior Accessories & Roof Cargo — Waterproof anti-UV car covers, roof racks, crossbars, mud flaps, and cargo tie-down belts.
- `CAT-14-C0005` (L2 ← `CAT-14`): **قطع غيار الدراجات النارية وخوذات القيادة** / Motorcycle Parts & Helmets — Dry mechanical spare parts for motorcycles/three-wheelers (Bajaj/TVS) and DOT/ECE-certified motorcycle riding helmets.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-14-000001` (**فحمات وأقراص فرامل** / Brake Pads, Shoes & Rotors — `CAT-14-S0001`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000002` (**فلتر سيارة جاف (هواء/زيت/مقصورة)** / Dry Automotive Filter (Air / Oil / Cabin / Fuel) — `CAT-14-S0002`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000003` (**شمعة إشعال أو كويل** / Spark Plug & Ignition Coil — `CAT-14-S0002`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000004` (**سير محرك أو سير تايمنج** / Drive Belt & Timing Belt — `CAT-14-S0002`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000005` (**مصباح أو لمبة سيارة** / Headlight, Tail Light & Automotive Bulb — `CAT-14-S0003`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000006` (**مساحات زجاج السيارة** / Windshield Wiper Blade — `CAT-14-S0003`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000007` (**مرآة جانبية أو قطعة هيكل سيارة** / Side Mirror & Exterior Body Part — `CAT-14-S0004`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000008` (**قطع ميكانيكية للمحرك والتبريد والكلتش** / Dry Engine, Cooling & Drivetrain Part — `CAT-14-S0004`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000009` (**إطار مركبة** / Automotive / Motorcycle Tire — `CAT-14-S0005`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000010` (**جنط سيارة (ألمنيوم/حديد)** / Automotive Wheel Rim — `CAT-14-S0006`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000011` (**مسجل أو شاشة وسائط للسيارة** / Car Stereo & Android Head Unit — `CAT-14-S0007`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000012` (**كاميرا سيارة (داش كام / رجوع للخلف)** / Car Dashcam & Backup Camera — `CAT-14-S0008`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000013` (**جهاز فحص أعطال OBD-II** / OBD-II Diagnostic Scanner — `CAT-14-S0009`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000014` (**منفاخ إطارات كهربائي 12 فولت** / 12V Portable Tire Inflator / Compressor — `CAT-14-S0009`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000015` (**تلبيسة مقاعد أو دواسات أرضية للسيارة** / Car Seat Cover & Floor Mat Set — `CAT-14-S0010`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000016` (**غطاء سيارة أو مظلة شمس أو حامل سقف** / Car Body Cover, Sunshade & Roof Rack — `CAT-14-S0011`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000017` (**قطعة غيار دراجة نارية** / Motorcycle Spare Part — `CAT-14-C0005`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-14-000018` (**خوذة دراجة نارية** / Motorcycle Helmet — `CAT-14-C0005`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "allowed_variant_axes": [
    {
      "axis": "placement_on_vehicle",
      "attribute_id": "ATTR-14-009",
      "rule": "Allowed for Left vs Right mirrors/headlights or Front vs Rear brake pads of the same vehicle model family when clearly differentiated by MPN."
    },
    {
      "axis": "bulb_socket_base_code",
      "attribute_id": "ATTR-14-018",
      "rule": "Allowed for the same LED/halogen bulb series offered across H4, H7, H11 socket bases."
    },
    {
      "axis": "wiper_blade_length_in",
      "attribute_id": "ATTR-14-021",
      "rule": "Allowed for universal wiper blade product lines across inch lengths (16-26 in)."
    },
    {
      "axis": "color_finish",
      "attribute_id": "ATTR-14-025",
      "rule": "Allowed for seat covers, floor mats, steering covers, and motorcycle helmets."
    },
    {
      "axis": "helmet_size",
      "attribute_id": "ATTR-14-027",
      "rule": "Allowed for motorcycle helmets (S/M/L/XL) within the same helmet shell model."
    }
  ],
  "separate_master_product_triggers": [
    "Different tire size (e.g., 195/60R15 vs 205/55R16) or different OEM part number (MPN) must be distinct Master Products.",
    "Genuine OE vs Aftermarket parts for the same vehicle must NEVER be merged under one Master Product."
  ],
  "forbidden_variant_axes": [
    "Price, stock, condition (New/Used), DOT batch year (offer-level), merchant warranty, or free-installation promises."
  ]
}
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-14
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (571 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
