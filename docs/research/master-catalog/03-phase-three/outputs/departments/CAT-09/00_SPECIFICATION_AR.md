# CAT-09 | الإكسسوارات الشخصية (Personal Accessories) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-09` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** النوع، اللون، الخامة.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 9 فئة L2، 4 فئة L3 اختيارية، 16 نوع منتج (`PT`)، 8 خاصية فريدة، 118 ربط خاصية محلول، 8 وسمًا، 4 مجموعة، 14 كلمة مفتاحية، 7 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-09-C0001` (L2 ← `CAT-09`): **النظارات الشمسية وإطارات النظارات غير الطبية** / Sunglasses & Non-Prescription Eyewear — 
- `CAT-09-S0001` (L3 ← `CAT-09-C0001`): **النظارات الشمسية** / Sunglasses — 
- `CAT-09-S0002` (L3 ← `CAT-09-C0001`): **إطارات النظارات غير الطبية ونظارات الضوء الأزرق** / Non-Prescription Frames & Blue-Light Glasses — 
- `CAT-09-C0002` (L2 ← `CAT-09`): **الأحزمة وإكسسوارات الخصر** / Belts & Waist Accessories — 
- `CAT-09-C0003` (L2 ← `CAT-09`): **المحافظ وحاملات البطاقات** / Wallets & Cardholders — 
- `CAT-09-C0004` (L2 ← `CAT-09`): **الأوشحة والشالات وربطات العنق** / Scarves, Shawls & Neckwear — 
- `CAT-09-S0003` (L3 ← `CAT-09-C0004`): **الأوشحة والشالات** / Scarves & Shawls — 
- `CAT-09-S0004` (L3 ← `CAT-09-C0004`): **ربطات العنق والفيونكات ومناديل الجيب** / Neckties, Bowties & Pocket Squares — 
- `CAT-09-C0005` (L2 ← `CAT-09`): **القبعات والكابات وأغطية الرأس** / Hats, Caps & Headwear — 
- `CAT-09-C0006` (L2 ← `CAT-09`): **القفازات الشخصية واليومية** / Fashion & Everyday Gloves — 
- `CAT-09-C0007` (L2 ← `CAT-09`): **المظلات الشخصية** / Personal Umbrellas — 
- `CAT-09-C0008` (L2 ← `CAT-09`): **إكسسوارات الشعر غير الكهربائية** / Hair Accessories (Non-Electric) — 
- `CAT-09-C0009` (L2 ← `CAT-09`): **إكسسوارات البدلات الرسمية وسلاسل المفاتيح** / Formal Dress Accents & Keychains — 

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-09-000001` (**نظارة شمسية** / Sunglasses — `CAT-09-S0001`): نوع منتج موحد | *مبرر الفصل:* Requires dedicated optical UV/filter-category and lens-bridge-temple sizing attributes.
- `PT-09-000002` (**إطار نظارة غير طبي** / Non-Prescription Eyeglass Frame — `CAT-09-S0002`): نوع منتج موحد | *مبرر الفصل:* Empty or demo-lens frames sold for fashion or later optical fitting without corrective lenses; avoids EX-10 medical device classification.
- `PT-09-000003` (**نظارة حجب الضوء الأزرق (بدون مقاس طبي)** / Non-Prescription Blue-Light Blocking Glasses — `CAT-09-S0002`): نوع منتج موحد | *مبرر الفصل:* High demand on Jiji Ethiopia ('Blue Cut Eyeglass'); requires zero-diopter plano attestation and clear lens coating attributes.
- `PT-09-000004` (**حزام خصر (جلدي / قماشي / أوتوماتيكي)** / Waist Belt — `CAT-09-C0002`): نوع منتج موحد | *مبرر الفصل:* Core waist accessory requiring strap length (cm), width (mm), and buckle mechanism (pin, ratchet/automatic, plaque).
- `PT-09-000005` (**حمالات بنطال وإبزيم حزام منفصل** / Suspenders & Replacement Belt Buckles — `CAT-09-C0002`): نوع منتج موحد | *مبرر الفصل:* Distinct attachment mechanism (clip/button Y-back or X-back suspenders; strap-width compatibility for standalone buckles).
- `PT-09-000006` (**محفظة جيب (ثنائية / ثلاثية / بسحاب)** / Pocket Wallet — `CAT-09-C0003`): نوع منتج موحد | *مبرر الفصل:* Requires fold style, card slot count, bill compartment, coin pocket, and RFID blocking attributes.
- `PT-09-000007` (**حاملة بطاقات ومشبك نقود** / Cardholder & Money Clip — `CAT-09-C0003`): نوع منتج موحد | *مبرر الفصل:* Slim pocket organizers (including pop-up aluminum cardholders prominent on Jiji Ethiopia) without full billfold compartments.
- `PT-09-000008` (**وشاح أو شال** / Scarf & Shawl — `CAT-09-S0003`): نوع منتج موحد | *مبرر الفصل:* Textiles worn around neck/shoulders, specified by length x width (cm), fabric weight, and weave/pattern.
- `PT-09-000009` (**ربطة عنق أو فيونكة أو منديل جيب** / Necktie, Bowtie & Pocket Square — `CAT-09-S0004`): نوع منتج موحد | *مبرر الفصل:* Formal neckwear distinguished by self-tie vs pre-tied format, blade width (cm), and suit-pairing conventions.
- `PT-09-000010` (**قبعة أو كاب (بيسبول / شمسية / فيدورا / دلو)** / Structured Hat & Cap — `CAT-09-C0005`): نوع منتج موحد | *مبرر الفصل:* Brimmed or structured headwear requiring head circumference (cm), brim style, and adjustable closure type (snapback, strapback, fitted).
- `PT-09-000011` (**قبعة صوفية محبوكة (بيني / كوفي)** / Beanie & Knit Skull Cap — `CAT-09-C0005`): نوع منتج موحد | *مبرر الفصل:* Brimless stretch-knit headwear (beanies, skull caps, East African Kofia/Kufi) suited for cool Addis Ababa highland evenings.
- `PT-09-000012` (**قفاز شخصي أو شتوي** / Fashion & Winter Glove — `CAT-09-C0006`): نوع منتج موحد | *مبرر الفصل:* Everyday cold-weather and dress gloves with palm sizing, lining material, and touchscreen-tip attributes; excludes PPE and sports gloves.
- `PT-09-000013` (**مظلة شخصية (مطرية / شمسية)** / Personal Umbrella — `CAT-09-C0007`): نوع منتج موحد | *مبرر الفصل:* Essential seasonal item for Ethiopia's Kiremt rainy season and high-altitude UV; defined by canopy diameter (cm), rib count, fold type, and auto-open mechanism.
- `PT-09-000014` (**إكسسوار شعر غير كهربائي (مشبك / طوق / ربطة)** / Non-Electric Hair Accessory — `CAT-09-C0008`): نوع منتج موحد | *مبرر الفصل:* Covers claw clips, headbands, scrunchies, and barrettes with grip mechanism and pack-count attributes; excludes grooming brushes/electric tools (CAT-19).
- `PT-09-000015` (**أزرار أكمام ومشبك ربطة عنق (غير ثمينة)** / Cufflinks & Tie Clip (Fashion/Base Metal) — `CAT-09-C0009`): نوع منتج موحد | *مبرر الفصل:* Formal menswear metal accents (stainless steel, brass, alloy) distinct from fine precious-metal jewelry in CAT-08.
- `PT-09-000016` (**سلسلة مفاتيح ومنظم مفاتيح شخصي** / Keychain & Personal Key Organizer — `CAT-09-C0009`): نوع منتج موحد | *مبرر الفصل:* Pocket key rings, leather fobs, and compact key organizers defined by clasp style and key capacity.

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "master_product_grouping": "Group under one Master Product when Brand, Model, Product Type, Primary Material, and core design are identical.",
  "allowed_variant_axes_by_product_type": [
    {
      "product_type_ids": [
        "PT-09-000001",
        "PT-09-000002",
        "PT-09-000003"
      ],
      "axes": [
        "ATTR-09-002 (Frame Color)",
        "ATTR-09-012 (Lens Color)",
        "ATTR-09-005 (Lens Width mm)",
        "ATTR-09-010 (Polarized)"
      ],
      "split_master_rule": "Different model codes (e.g., Ray-Ban RB3025 vs RB3479 Folding Aviator) or different frame materials (Acetate vs Titanium) must be separate Master Products."
    },
    {
      "product_type_ids": [
        "PT-09-000004"
      ],
      "axes": [
        "ATTR-09-002 (Color)",
        "ATTR-09-013 (Belt Length cm)",
        "ATTR-09-024 (Pack Quantity)"
      ],
      "split_master_rule": "Different buckle types (Ratchet vs Pin) or different strap materials (Full-Grain Leather vs Canvas Webbing) must be separate Master Products."
    },
    {
      "product_type_ids": [
        "PT-09-000006",
        "PT-09-000007",
        "PT-09-000008",
        "PT-09-000009",
        "PT-09-000013",
        "PT-09-000015",
        "PT-09-000016"
      ],
      "axes": [
        "ATTR-09-002 (Color)",
        "ATTR-09-024 (Pack Quantity)"
      ],
      "split_master_rule": "Different structural designs (e.g., Bifold vs Pop-Up Aluminum Cardholder, Manual vs Auto-Open Umbrella) must be separate Master Products."
    },
    {
      "product_type_ids": [
        "PT-09-000010",
        "PT-09-000011",
        "PT-09-000012"
      ],
      "axes": [
        "ATTR-09-002 (Color)",
        "ATTR-09-019 (Hat Size)",
        "ATTR-09-021 (Glove Size)"
      ],
      "split_master_rule": "One-size 
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `component_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `optical_clip_on_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `garment_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `accessory_storage_fitment`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **Strict Exclusion of Prescription Ophthalmic Medical Devices (EX-10)** ():  [`NEEDS_VERIFICATION`]
- **UV400 & ISO 12312-1 Sunglasses Safety Claims** ():  [`NEEDS_VERIFICATION`]
- **Strict Exclusion of Perfumes & Cosmetics (EX-04)** ():  [`NEEDS_VERIFICATION`]
- **Counterfeit Luxury Brand & Material Misrepresentation Controls** ():  [`NEEDS_VERIFICATION`]
- **Child Choking Hazard & Nickel/Skin-Contact Disclosure** ():  [`NEEDS_VERIFICATION`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-09
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (220 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
