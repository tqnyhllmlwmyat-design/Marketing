# CAT-03 | الإلكترونيات (Electronics) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-03` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** النوع، الدقة، الحجم، الاتصال.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 8 فئة L2، 19 فئة L3 اختيارية، 21 نوع منتج (`PT`)، 36 خاصية فريدة، 321 ربط خاصية محلول، 8 وسمًا، 5 مجموعة، 14 كلمة مفتاحية، 8 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-03-C0001` (L2 ← `CAT-03`): **أجهزة التلفاز وشاشات الفيديو المنزلية** / TVs & Home Video Displays — Consumer televisions, streaming media boxes, FTA satellite decoders, and dedicated TV mounting/remote hardware.
- `CAT-03-S0001` (L3 ← `CAT-03-C0001`): **أجهزة التلفاز الذكية وLED وQLED وOLED** / Smart, LED, QLED & OLED TVs — 
- `CAT-03-S0002` (L3 ← `CAT-03-C0001`): **أجهزة البث التلفزيوني والريسيفرات الرقمية** / Streaming Media Players & Satellite Decoders — 
- `CAT-03-S0003` (L3 ← `CAT-03-C0001`): **حوامل التلفاز وأجهزة التحكم عن بُعد** / TV Wall Mounts, Stands & Remotes — 
- `CAT-03-C0002` (L2 ← `CAT-03`): **أجهزة العرض الضوئي ومستلزماتها** / Projectors & Projection Equipment — Home cinema, business/classroom, short-throw, and portable video projectors along with physical projection screens and mounts.
- `CAT-03-S0004` (L3 ← `CAT-03-C0002`): **أجهزة العرض الضوئي للمنزل والأعمال** / Home, Business & Portable Projectors — 
- `CAT-03-S0005` (L3 ← `CAT-03-C0002`): **شاشات العرض وحوامل البروجكتر** / Projection Screens & Mounts — 
- `CAT-03-C0003` (L2 ← `CAT-03`): **سماعات الرأس والأذن والصوت الشخصي** / Headphones & Personal Audio — Personal listening devices including over-ear, on-ear, true wireless earbuds, neckband, and wired earphones.
- `CAT-03-S0006` (L3 ← `CAT-03-C0003`): **سماعات الرأس (فوق الأذن وعلى الأذن)** / Over-Ear & On-Ear Headphones — 
- `CAT-03-S0007` (L3 ← `CAT-03-C0003`): **سماعات الأذن اللاسلكية والسلكية** / True Wireless Earbuds & Wired Earphones — 
- `CAT-03-C0004` (L2 ← `CAT-03`): **مكبرات الصوت وأنظمة الصوت المنزلية** / Speakers, Soundbars & Home Audio — Portable Bluetooth speakers, party speakers, TV soundbars, subwoofers, home theater systems, and PA/Hi-Fi amplifiers.
- `CAT-03-S0008` (L3 ← `CAT-03-C0004`): **مكبرات الصوت المحمولة والبلوتوث** / Portable Bluetooth & Party Speakers — 
- `CAT-03-S0009` (L3 ← `CAT-03-C0004`): **أجهزة الساوند بار والمسرح المنزلي** / Soundbars, Subwoofers & Home Theater Systems — 
- `CAT-03-S0010` (L3 ← `CAT-03-C0004`): **مضخمات الصوت وأنظمة النداء العام (PA)** / Amplifiers & PA Audio Systems — 
- `CAT-03-C0005` (L2 ← `CAT-03`): **الميكروفونات ومعدات تسجيل الصوت** / Microphones & Studio/Creator Audio — Wireless lavalier microphones, studio condenser/dynamic microphones, conference mics, digital voice recorders, and USB/XLR audio interfaces.
- `CAT-03-S0011` (L3 ← `CAT-03-C0005`): **ميكروفونات لاسلكية وللصناع (لافاليير)** / Wireless Lavalier & Vlogging Microphones — 
- `CAT-03-S0012` (L3 ← `CAT-03-C0005`): **ميكروفونات الاستوديو والمؤتمرات وواجهات الصوت** / Studio, Conference Microphones & Audio Interfaces — 
- `CAT-03-C0006` (L2 ← `CAT-03`): **الكاميرات والعدسات ومعدات التصوير** / Cameras, Lenses & Photography Gear — Interchangeable-lens mirrorless and DSLR cameras, compact and action cameras, camera lenses, mount adapters, flashes, studio LED lights, tripods, and gimbals.
- `CAT-03-S0013` (L3 ← `CAT-03-C0006`): **الكاميرات الرقمية والاحترافية وكاميرات الأكشن** / Mirrorless, DSLR, Compact & Action Cameras — 
- `CAT-03-S0014` (L3 ← `CAT-03-C0006`): **عدسات الكاميرات ومحولات العدسات** / Camera Lenses & Mount Adapters — 
- `CAT-03-S0015` (L3 ← `CAT-03-C0006`): **إضاءة التصوير والفلاشات والحوامل والجيمبال** / Studio Lighting, Flashes, Tripods & Gimbals — 
- `CAT-03-C0007` (L2 ← `CAT-03`): **كاميرات المراقبة وأنظمة الحماية المادية** / Security & CCTV Hardware — Physical, overt CCTV surveillance cameras (IP, Analog Turbo HD, Wi-Fi, Solar 4G), NVR/DVR recorders, complete surveillance kits, and video intercom hardware.
- `CAT-03-S0016` (L3 ← `CAT-03-C0007`): **كاميرات المراقبة (IP وتناظرية وواي فاي وشمسية)** / IP, Analog, Wi-Fi & Solar CCTV Cameras — 
- `CAT-03-S0017` (L3 ← `CAT-03-C0007`): **أجهزة التسجيل NVR/DVR وأطقم المراقبة الكاملة** / NVR/DVR Recorders & Complete CCTV Kits — 
- `CAT-03-C0008` (L2 ← `CAT-03`): **ملحقات الطاقة والحماية وكابلات الصوت والصورة** / Power Protection, Surge Accessories & AV Cables — Surge protectors, automatic voltage regulators (AVRs/stabilizers) for electronics, power strips, travel/plug adapters (Ethiopia Type C/E/F/L), and AV signal cables/splitters.
- `CAT-03-S0018` (L3 ← `CAT-03-C0008`): **مشتركات الحماية ومنظمات الجهد الكهربائي (AVR)** / Surge Protectors, Voltage Stabilizers & Power Strips — 
- `CAT-03-S0019` (L3 ← `CAT-03-C0008`): **كابلات ومحولات الصوت والصورة (HDMI/Optical/BNC)** / AV Cables, Splitters & Signal Adapters — 

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-03-000001` (**جهاز تلفاز** / Television — `CAT-03-S0001`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000002` (**جهاز بث تلفزيوني (TV Box / Stick)** / Streaming Media Player — `CAT-03-S0002`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000003` (**رسيفر فضائي رقمي (أجهزة فقط)** / Digital Satellite Receiver / Decoder — `CAT-03-S0002`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000004` (**حامل جداري أو أرضي للتلفاز** / TV Wall Mount / Stand — `CAT-03-S0003`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000005` (**جهاز تحكم عن بُعد (ريموت)** / Remote Control — `CAT-03-S0003`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000006` (**جهاز عرض ضوئي (بروجكتر)** / Video Projector — `CAT-03-S0004`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000007` (**شاشة عرض ضوئي** / Projection Screen — `CAT-03-S0005`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000008` (**سماعة رأس (فوق/على الأذن)** / Over-Ear / On-Ear Headphones — `CAT-03-S0006`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000009` (**سماعة أذن داخلية (TWS/سلكية)** / Earbuds & In-Ear Earphones — `CAT-03-S0007`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000010` (**مكبر صوت بلوتوث محمول** / Portable Bluetooth Speaker — `CAT-03-S0008`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000011` (**ساوند بار / نظام مسرح منزلي** / Soundbar & Home Theater System — `CAT-03-S0009`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000012` (**مضخم صوت / مكبر نداء عام (PA)** / Audio Amplifier & PA Speaker — `CAT-03-S0010`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000013` (**ميكروفون (لاسلكي/استوديو/USB)** / Microphone — `CAT-03-S0011`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000014` (**واجهة صوت / مسجل صوت رقمي** / Audio Interface & Digital Voice Recorder — `CAT-03-S0012`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000015` (**كاميرا رقمية (Mirrorless/DSLR/أكشن)** / Digital Camera — `CAT-03-S0013`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000016` (**عدسة كاميرا / محول عدسة** / Camera Lens & Mount Adapter — `CAT-03-S0014`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000017` (**إضاءة تصوير / فلاش / حامل / جيمبال** / Photography Lighting, Flash, Tripod & Gimbal — `CAT-03-S0015`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000018` (**كاميرا مراقبة CCTV** / CCTV Security Camera — `CAT-03-S0016`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000019` (**جهاز تسجيل NVR/DVR أو طقم مراقبة كامل** / NVR/DVR Recorder & CCTV Surveillance Kit — `CAT-03-S0017`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000020` (**مشترك حماية / منظم جهد كهربائي (AVR)** / Surge Protector, AVR Stabilizer & Power Strip — `CAT-03-S0018`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-03-000021` (**كابل أو محول أو موزع صوت وصورة** / AV Cable, Splitter & Signal Adapter — `CAT-03-S0019`): نوع منتج موحد | *مبرر الفصل:* خصائص ومتغيرات مستقلة

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "principles": [
    "Only purchasable buyer-selectable options of the SAME master product model form variants; differences in chipset, sensor, panel technology, resolution tier, lens mount, or mains voltage architecture (110V-only vs 220V) MUST be separate Master Products.",
    "Never generate invalid Cartesian products of color x size; only verified manufacturer SKU combinations are allowed.",
    "Merchant-specific condition (New vs Used), price (ETB/USD), warranty, and stock live strictly on the Offer layer, never as Master Product variants."
  ],
  "by_product_type": [
    {
      "product_type_ids": [
        "PT-03-000001"
      ],
      "allowed_variant_axes": [
        "screen_or_physical_size (32\", 43\", 50\", 55\", 65\", 75\", 85\", 100\")"
      ],
      "separate_master_triggers": [
        "Different panel tech (LED vs QLED vs OLED)",
        "Different resolution (FHD vs 4K vs 8K)",
        "Different model year/series (e.g., LG C3 vs C4)"
      ]
    },
    {
      "product_type_ids": [
        "PT-03-000008",
        "PT-03-000009",
        "PT-03-000010"
      ],
      "allowed_variant_axes": [
        "color"
      ],
      "separate_master_triggers": [
        "Wired vs Wireless edition",
        "ANC vs Non-ANC model"
      ]
    },
    {
      "product_type_ids": [
        "PT-03-000015"
      ],
      "allowed_variant_axes": [
        "camera_kit_configuration (Body Only vs Kit Lens)",
        "color"
      ],
      "separate_master_triggers": [
        "Different lens mount",
        "Different mark/generation (e.g., Sony A7 III vs A7 IV)"
      ]
    },
    {
      "product_type_ids": [
        "PT-03-000016"
      ],
      "allowed_variant_axes": [
        "lens_mount (only when identical third-party lens model such as Sigma 24-70mm f/2.8 
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `compatibility`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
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


## ملحق تصحيح المرحلة الثالثة — CAT-03
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (284 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
