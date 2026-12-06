# CAT-06 | الأحذية (Footwear) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-06` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** الجنس، المقاس، اللون.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 6 فئة L2، 13 فئة L3 اختيارية، 16 نوع منتج (`PT`)، 33 خاصية فريدة، 268 ربط خاصية محلول، 7 وسمًا، 4 مجموعة، 13 كلمة مفتاحية، 7 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-06-C0001` (L2 ← `CAT-06`): **أحذية رجالية** / Men's Footwear — Everyday, formal, casual, boot, and open footwear sized and lasted for adult men.
- `CAT-06-S0001` (L3 ← `CAT-06-C0001`): **سنيكرز وأحذية كاجوال رجالية** / Men's Sneakers & Casual Shoes — Low-top, mid-top, and high-top casual sneakers, canvas shoes, and everyday slip-ons for men.
- `CAT-06-S0002` (L3 ← `CAT-06-C0001`): **أحذية رسمية ولوفر رجالية** / Men's Formal Shoes & Loafers — Oxfords, Derbies, brogues, monk straps, and leather/suede loafers for office and formal wear.
- `CAT-06-S0003` (L3 ← `CAT-06-C0001`): **أحذية بوت رجالية** / Men's Boots — Non-PPE Chelsea, desert/chukka, lace-up casual, and weatherproof leather/suede boots for men.
- `CAT-06-S0004` (L3 ← `CAT-06-C0001`): **صنادل وشباشب رجالية** / Men's Sandals & Slippers — Open-toe sandals, slides, flip-flops, and indoor house slippers for men.
- `CAT-06-C0002` (L2 ← `CAT-06`): **أحذية نسائية** / Women's Footwear — Casual, dress, heeled, flat, boot, and open footwear sized and lasted for adult women.
- `CAT-06-S0005` (L3 ← `CAT-06-C0002`): **سنيكرز وأحذية كاجوال نسائية** / Women's Sneakers & Casual Shoes — Everyday sneakers, platform sneakers, canvas shoes, and casual slip-ons for women.
- `CAT-06-S0006` (L3 ← `CAT-06-C0002`): **أحذية كعب عالٍ وسهرة نسائية** / Women's Heels & Dress Shoes — Pumps, stilettos, block heels, kitten heels, wedges, and heeled dress sandals for women.
- `CAT-06-S0007` (L3 ← `CAT-06-C0002`): **أحذية مسطحة ولوفر نسائية** / Women's Flats & Loafers — Ballet flats, Mary Janes, women's loafers, and low-heel mules for office and daily wear.
- `CAT-06-S0008` (L3 ← `CAT-06-C0002`): **أحذية بوت نسائية** / Women's Boots — Ankle boots, Chelsea boots, mid-calf boots, knee-high boots, and rain/winter boots for women.
- `CAT-06-S0009` (L3 ← `CAT-06-C0002`): **صنادل وشباشب نسائية** / Women's Sandals & Slippers — Flat sandals, slides, flip-flops, clogs, and cozy indoor slippers for women.
- `CAT-06-C0003` (L2 ← `CAT-06`): **أحذية الأطفال والرضع** / Kids' & Baby Footwear — Structured-sole footwear for infants/toddlers (first-walkers), preschool, and grade-school/youth children.
- `CAT-06-S0010` (L3 ← `CAT-06-C0003`): **أحذية الرضع والخطوات الأولى** / Baby & Toddler First-Walkers — Soft-sole and flexible anti-slip first-walker shoes for infants and toddlers (approx. EU 16–24 / Nike 1C–7C).
- `CAT-06-S0011` (L3 ← `CAT-06-C0003`): **سنيكرز وأحذية يومية للأطفال** / Kids' Sneakers & Everyday Shoes — Hook-and-loop, elastic-lace, and lace-up everyday sneakers and casual shoes for boys and girls.
- `CAT-06-S0012` (L3 ← `CAT-06-C0003`): **أحذية مدرسية ورسمية للأطفال** / Kids' School & Formal Shoes — Durable leather and synthetic black/brown uniform school shoes and dress shoes for children.
- `CAT-06-S0013` (L3 ← `CAT-06-C0003`): **صنادل وبوت للأطفال** / Kids' Sandals & Boots — Open sandals, clogs, and weather/rain boots for children.
- `CAT-06-C0004` (L2 ← `CAT-06`): **أحذية رياضية** / Sports & Athletic Footwear — General-purpose running, walking, gym training, and court athletic shoes for men, women, and youth (excluding specialized technical sport equipment boots owned by CAT-15).
- `CAT-06-C0005` (L2 ← `CAT-06`): **أحذية العمل والسلامة** / Work & Safety Footwear — Standalone occupational shoes, waterproof PVC work boots, and protective-toe safety boots/shoes (EN ISO 20345 / ASTM F2413) for construction, factory, and warehouse use.
- `CAT-06-C0006` (L2 ← `CAT-06`): **ملحقات الأحذية غير الكيميائية** / Non-Chemical Footwear Accessories — Physical, non-chemical, non-medical shoe accessories including replacement shoelaces, non-medical comfort insoles/heel pads, wooden/plastic shoe trees, shoe horns, and reusable waterproof shoe covers.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-06-000001` (**حذاء سنيكرز كاجوال** / Casual Sneakers — `CAT-06-S0001`): Everyday lifestyle sneakers and canvas trainers designed for urban walking and casual wear rather than competitive sport. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000002` (**حذاء رسمي (أوكسفورد / ديربي)** / Formal Dress Shoes (Oxfords & Derbies) — `CAT-06-S0002`): Lace-up or monk-strap structured dress shoes typically crafted from leather or synthetic leather for formal and business occasions. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000003` (**حذاء لوفر / سهل الارتداء** / Loafers & Slip-On Shoes — `CAT-06-S0002`): Laceless low-cut shoes (penny, tassel, driving, and casual slip-ons) worn for smart-casual and office settings. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000004` (**حذاء بكعب عالٍ** / Heels & Pumps — `CAT-06-S0006`): Women's elevated-heel footwear including stilettos, block heels, pumps, kitten heels, wedges, and heeled dress sandals. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000005` (**حذاء مسطح (باليرينا / ماري جين)** / Ballet Flats & Mary Janes — `CAT-06-S0007`): Closed-toe flat or very-low-heel women's and girls' shoes with flexible soles and optional instep strap. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000006` (**حذاء بوت كاجوال وموضة** / Casual & Fashion Boots — `CAT-06-S0003`): Ankle, Chelsea, chukka, mid-calf, knee-high, and weather/rain boots without certified industrial protective toe caps. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000007` (**صندل / شبشب مفتوح** / Sandals & Slides — `CAT-06-S0004`): Open footwear secured by straps or a single vamp band, including leather sandals, sport sandals, slides, and flip-flops. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000008` (**شبشب منزلي / كلوغ / ميول** / House Slippers, Clogs & Mules — `CAT-06-S0004`): Backless or soft-lined indoor slippers, EVA/suede clogs, and casual slip-on mules. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000009` (**حذاء جري وتدريب رياضي** / Running & Training Shoes — `CAT-06-C0004`): Cushioned road-running, walking, and gym cross-training shoes engineered for athletic impact absorption and breathable support. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000010` (**حذاء ملاعب وكرة (سلة / قدم خماسي)** / Court & Turf Athletic Shoes — `CAT-06-C0004`): Basketball, indoor futsal/turf, and tennis court footwear worn for recreational sport and streetwear (excluding specialized metal-stud/track-spike equipment in CAT-15). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000011` (**بوت سلامة مهنية** / Safety & Protective Work Boots — `CAT-06-C0005`): Ankle-high or mid-calf industrial safety boots (leather or waterproof PVC) featuring protective steel/composite toe caps and slip/puncture-resistant outsoles. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000012` (**حذاء سلامة مهنية منخفض** / Safety & Occupational Low-Cut Shoes — `CAT-06-C0005`): Low-cut leather or sneaker-style occupational safety shoes with protective toe caps for warehousing, factory floors, and logistics. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000013` (**حذاء مدرسي للأطفال** / Kids' School Shoes — `CAT-06-S0012`): Uniform-compliant durable leather or synthetic school shoes for boys and girls, typically featuring scuff-resistant toes and hook-and-loop or lace closures. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000014` (**حذاء رضع وخطوات أولى** / Baby & Toddler First-Walker Shoes — `CAT-06-S0010`): Lightweight, flexible, anti-slip footwear for pre-walkers and toddlers learning to walk (excludes knitted crib socks in CAT-05/CAT-17). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000015` (**نعل داخلي مريح غير طبي** / Non-Medical Comfort Insoles & Heel Pads — `CAT-06-C0006`): Over-the-counter foam, gel, or leather cushioning insoles, heel liners, and toe pads making no medical or orthopedic therapeutic claims. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-06-000016` (**أربطة وقوالب وأغطية أحذية** / Shoelaces, Shoe Trees & Waterproof Shoe Covers — `CAT-06-C0006`): Physical replacement shoelaces, shoe trees, shoe horns, and reusable silicone/PVC rain shoe covers (observed on Jiji Ethiopia). | *مبرر الفصل:* خصائص ومتغيرات مستقلة

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "master_product_identity_boundary": "A Master Product represents a single Brand + Model/Style + Upper Material + Construction + Gender/Age Line (e.g., Nike Air Force 1 '07 Low Leather Men's). Different models, mid vs. low collar heights, or leather vs. Gore-Tex waterproof editions are separate Master Products.",
  "allowed_variant_axes": [
    {
      "axis": "primary_color",
      "attribute_id": "ATTR-06-007",
      "required": true,
      "notes": "Represents purchasable colorway (distinct colorway codes / secondary accents belong to the color variant)."
    },
    {
      "axis": "size_value",
      "attribute_id": "ATTR-06-003",
      "required": true,
      "co_required_fields": [
        "ATTR-06-004 (size_system)",
        "ATTR-06-001 (gender)",
        "ATTR-06-005 (foot_length_cm when known)"
      ],
      "notes": "No universal EU-to-US auto-conversion is permitted; each variant stores its native size_system, gender, and brand-verified foot_length_cm."
    },
    {
      "axis": "shoe_width",
      "attribute_id": "ATTR-06-006",
      "required": false,
      "condition": "Enabled only when the brand/model explicitly manufactures multiple width fittings (e.g., Clarks D/E/EE or F/G/H; Nike Wide/Extra Wide)."
    }
  ],
  "offer_layer_separation": [
    "Merchant selling price (ETB default or USD)",
    "Available stock quantity per variant",
    "Condition (New or Used — approved baseline conditions only)",
    "Merchant stock location (Ethiopian Region & City)",
    "Merchant external SKU, warranty, and handling time"
  ],
  "anti_cartesian_product_rule": "Never auto-generate full Color x Size x Width matrices. Only instantiate variants that actually exist for the model and have valid manufacturer/merchant specifications.",
  "strict_variant_filter_matc
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `fits_inside`:  →  (حقول المطابقة: ; المجهول: Never display as compatible when foot_length_cm or size_range is missing; mark as 'unknown'.)
- `replacement_part_for`:  →  (حقول المطابقة: ; المجهول: Mark as 'unknown' if eyelet count or lace length is omitted.)
- `fits_over_or_inside`:  →  (حقول المطابقة: ; المجهول: Explicitly mark heels as 'incompatible' for flat rain covers.)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **Medical Orthopedic Footwear Exclusion (EX-10 / EFDA)** ():  [`NEEDS_VERIFICATION`]
- **Chemical Care & Adhesive Exclusion (EX-06 & EX-09)** ():  [`NEEDS_VERIFICATION`]
- **Safety Footwear Certification & Anti-Misrepresentation** ():  [`NEEDS_VERIFICATION`]
- **Footwear Sizing Standardization (No Universal Conversion)** ():  [`NEEDS_VERIFICATION`]
- **Leather Terminology & Domestic Standards** ():  [`NEEDS_VERIFICATION`]
- **Brand Authenticity & Replica Governance ('Master Quality')** ():  [`NEEDS_VERIFICATION`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-06
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (462 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
