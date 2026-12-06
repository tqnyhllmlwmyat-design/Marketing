# CAT-05 | الملابس والأزياء (Fashion) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-05` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** الجنس، المقاس، اللون.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 8 فئة L2، 11 فئة L3 اختيارية، 19 نوع منتج (`PT`)، 35 خاصية فريدة، 301 ربط خاصية محلول، 7 وسمًا، 5 مجموعة، 12 كلمة مفتاحية، 7 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-05-C0001` (L2 ← `CAT-05`): **ملابس رجالية** / Men's Apparel — Ready-to-wear and tailored casual, business, and formal physical garments designed for adult and teen men.
- `CAT-05-S0001` (L3 ← `CAT-05-C0001`): **قطع علوية وقمصان رجالية** / Men's Tops & Shirts — Men's T-shirts, polo shirts, casual button-downs, and formal dress shirts.
- `CAT-05-S0002` (L3 ← `CAT-05-C0001`): **بناطيل وشورتات رجالية** / Men's Bottoms & Denim — Men's jeans, chinos, dress trousers, cargo pants, and casual shorts.
- `CAT-05-S0003` (L3 ← `CAT-05-C0001`): **بدل وبليزرات رجالية** / Men's Suits & Tailoring — Men's formal 2-piece and 3-piece suits, tuxedos, dress blazers, and tailored waistcoats.
- `CAT-05-C0002` (L2 ← `CAT-05`): **ملابس نسائية** / Women's Apparel — Casual, workwear, evening, and formal garments for adult women, excluding maternity/nursing specialty wear owned by CAT-17.
- `CAT-05-S0004` (L3 ← `CAT-05-C0002`): **بلوزات وقطع علوية نسائية** / Women's Tops & Blouses — Women's blouses, shirts, T-shirts, tunics, and everyday tops.
- `CAT-05-S0005` (L3 ← `CAT-05-C0002`): **فساتين وأوفرولات نسائية** / Women's Dresses & Jumpsuits — Contemporary mini, midi, maxi, bodycon, office, and evening dresses and jumpsuits (non-traditional).
- `CAT-05-S0006` (L3 ← `CAT-05-C0002`): **بناطيل وتنانير نسائية** / Women's Bottoms & Skirts — Women's jeans, trousers, skirts, and shorts.
- `CAT-05-C0003` (L2 ← `CAT-05`): **ملابس أطفال (2–14 سنة)** / Kids' Apparel (Ages 2–14) — General boys' and girls' apparel for ages 2 to 14 years, including school uniforms and formal kids' sets. Strictly excludes newborn/infant 0–24M specialty garments (onesies, rompers, layettes) owned by CAT-17.
- `CAT-05-S0007` (L3 ← `CAT-05-C0003`): **ملابس يومية ورسمية للأطفال** / Kids' Everyday & Formal Wear — Kids' tops, bottoms, dresses, formal suits (የልጆች ሱፍ), and festive kids' outfits for ages 2–14.
- `CAT-05-S0008` (L3 ← `CAT-05-C0003`): **الزي المدرسي** / School Uniforms — Standardized school uniform shirts, trousers, skirts, jumpers, and blazers for Ethiopian public and private schools.
- `CAT-05-C0004` (L2 ← `CAT-05`): **الأزياء الإثيوبية التقليدية** / Traditional Ethiopian Apparel — Authentic Ethiopian heritage garments crafted in handwoven cotton (shemma/fetel), chiffon (shifon), or tilfi/tibeb embroidery, including Habesha Kemis, Zuria, Men's Habesha Libs, Kaba, Netela, and wearable Gabi.
- `CAT-05-S0009` (L3 ← `CAT-05-C0004`): **هبيشا كميس وزوريا وشيفون** / Habesha Kemis, Zuria & Shifon — Women's and girls' traditional Ethiopian dresses with tibeb or tilfi borders for holidays (Timkat, Meskel, Genna, Fasika) and weddings.
- `CAT-05-S0010` (L3 ← `CAT-05-C0004`): **الزي الحبشي الرجالي والكابا** / Men's Habesha Libs & Ceremonial Kaba — Men's traditional cotton tunics (kuta), matching trousers (suri), and embroidered ceremonial capes (kaba) for weddings and graduations.
- `CAT-05-S0011` (L3 ← `CAT-05-C0004`): **نطيلا وغابي التقليدية** / Netela & Gabi Traditional Wraps — Wearable traditional handwoven cotton shawls (2-layer Netela) and heavy wraps (4-layer Gabi) with tibeb borders worn as cultural attire.
- `CAT-05-C0005` (L2 ← `CAT-05`): **الأزياء المحتشمة والتقليدية** / Modest & Cultural Wear — Full-coverage modest garments widely worn in Ethiopia including Abayas, Kaftans, Jalabiyas, and coordinated modest sets.
- `CAT-05-C0006` (L2 ← `CAT-05`): **ملابس رياضية وكاجوال رياضي** / Activewear & Athleisure — Everyday athletic clothing such as tracksuits, joggers, gym T-shirts, sports jerseys, and leggings. Excludes sport-specific protective gear and equipment (CAT-15) and athletic footwear (CAT-06).
- `CAT-05-C0007` (L2 ← `CAT-05`): **المعاطف والسترات والتريكو** / Outerwear & Knitwear — Jackets, coats, raincoats, bombers, puffer jackets, sweaters, cardigans, and hoodies suited for Ethiopian highland climates and rainy seasons.
- `CAT-05-C0008` (L2 ← `CAT-05`): **الملابس الداخلية والنوم والجوارب** / Underwear, Sleepwear & Socks — Everyday undergarments, pajamas, loungewear, and socks for men, women, and kids (2–14Y). Excludes medical compression garments (excluded) and nursing bras/postpartum underwear (CAT-17).

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-05-000001` (**تيشيرت** / T-Shirt — `CAT-05-S0001`): Pullover knit top with short or long sleeves and collarless neckline (crew, V-neck, Henley). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000002` (**قميص بأزرار (رسمي/كاجوال)** / Button-Down & Dress Shirt — `CAT-05-S0001`): Woven collared shirt with full or half front button placket for office, formal, or smart-casual wear. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000003` (**قميص بولو** / Polo Shirt — `CAT-05-S0001`): Knitted pique or jersey shirt with fold-over collar and 2–3 button placket. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000004` (**بلوزة وقطعة علوية نسائية** / Blouse & Women's Top — `CAT-05-S0004`): Tailored or draped upper-body garment for women including blouses, tunics, and off-the-shoulder tops. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000005` (**بنطال جينز** / Jeans & Denim Pants — `CAT-05-S0002`): Trousers constructed from denim twill, sized by numeric waist (or regional numeric/alpha) and optional inseam length. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000006` (**بنطال قماش وكاجوال** / Trousers, Chinos & Dress Pants — `CAT-05-S0002`): Non-denim full-length pants including formal tailored trousers, cotton chinos, linen pants, and cargo trousers. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000007` (**شورت** / Shorts — `CAT-05-S0002`): Above-knee or knee-length lower-body garment in woven, denim, or athletic knit fabric. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000008` (**فستان عصري** / Contemporary Dress — `CAT-05-S0005`): One-piece non-traditional dress (mini, midi, maxi, wrap, bodycon, cocktail, evening) for women or girls (2–14Y). Excludes Habesha Kemis (PT-05-000014) and maternity dresses (CAT-17). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000009` (**تنورة** / Skirt — `CAT-05-S0006`): Waist-worn lower garment in pleated, pencil, A-line, midi, or maxi silhouette. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000010` (**بدلة رسمية وبليزر** / Suit & Tailored Blazer — `CAT-05-S0003`): Structured tailored jacket/blazer or coordinated 2-piece/3-piece formal suit (e.g., Ambassador Garment or Lucatelli executive suits observed in Addis Ababa). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000011` (**جاكيت ومعطف** / Jacket, Coat & Rainwear — `CAT-05-C0007`): Outerwear including bomber jackets, denim jackets, puffer jackets, trench coats, wool overcoats, and rain jackets. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000012` (**سويتر وهودي وكارديجان** / Sweater, Hoodie & Sweatshirt — `CAT-05-C0007`): Knitted pullovers, cardigans, quarter-zips, fleece sweatshirts, and hooded sweatshirts. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000013` (**بدلة رياضية وطقم كاجوال رياضي** / Tracksuit, Jersey & Athleisure Set — `CAT-05-C0006`): Coordinated athletic tracksuits, joggers, athletic leggings, and team/fan football jerseys worn for fitness or casual lifestyle. Excludes protective pads and competition equipment (CAT-15). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000014` (**فستان إثيوبي تقليدي (هبيشا كميس / زوريا / شيفون)** / Habesha Kemis, Zuria & Shifon Dress — `CAT-05-S0009`): Traditional Ethiopian women's or girls' ankle-length dress in handwoven shemma/fetel cotton or chiffon (shifon) finished with tibeb or tilfi embroidery; often sold with matching Netela. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000015` (**زي حبشي رجالي وكابا احتفالية** / Men's Habesha Libs & Ceremonial Kaba — `CAT-05-S0010`): Men's traditional Ethiopian ensemble (long cotton kuta tunic with tibeb trim and matching suri trousers) and embroidered ceremonial capes (kaba) for weddings, graduations, and kids' ceremonies. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000016` (**نطيلا وغابي (شال ولفافة قطنية إثيوبية)** / Netela & Gabi Traditional Cotton Wrap — `CAT-05-S0011`): Traditional Ethiopian handwoven wearable cotton shawls (lightweight 2-layer Netela) and thick layered wraps (4-layer Gabi) with tibeb borders worn over attire. Bed-use cotton blankets belong to CAT-11; non-traditional fashion scarves belong to CAT-09. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000017` (**عباية وقفطان وجلابية** / Abaya, Kaftan & Jalabiya — `CAT-05-C0005`): Full-length loose modest outer dress, embroidered kaftan, or jalabiya (e.g., Turkish Abaya and embellished kaftans observed on Jiji Ethiopia). Standalone hijabs/scarves belong in CAT-09 unless bundled as a matching set with an Abaya. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000018` (**ملابس داخلية ومنامات وجوارب** / Underwear, Sleepwear & Socks — `CAT-05-C0008`): Non-medical everyday underwear, bras, pajamas, sleepwear sets, and socks for men, women, and children (2–14Y). Excludes infant sleepsuits/crawling socks (CAT-17) and medical compression hosiery. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-05-000019` (**زي مدرسي وطقم أطفال (2–14 سنة)** / Kids' School Uniform & Coordinated Set — `CAT-05-S0008`): Multi-piece coordinated kids' outfits and standardized school uniform sets for ages 2–14Y. Strictly excludes 0–24M baby layette sets (CAT-17). | *مبرر الفصل:* خصائص ومتغيرات مستقلة

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "purchasable_variant_axes": [
    {
      "axis": "purchasable_color_variant",
      "attribute_id": "ATTR-05-005",
      "rule": "Use only when buyers select among distinct physical colorways of the same style/model. Map each purchasable_color_variant to one or more normalized color_family values (ATTR-05-003) for the approved اللون filter, and attach a localized display_color_name (ATTR-05-004) for PDP display."
    },
    {
      "axis": "size_value",
      "attribute_id": "ATTR-05-002",
      "rule": "Must be scoped by master size_system (ATTR-05-006), gender (ATTR-05-001), and age_group (ATTR-05-008). Never mix EU and US labels inside the same product's size axis."
    },
    {
      "axis": "inseam_cm",
      "attribute_id": "ATTR-05-012",
      "rule": "Optional secondary size axis strictly for Jeans (PT-05-000005) and Trousers (PT-05-000006) sold in distinct waist × length combinations (e.g., W32/L30 vs W32/L32)."
    }
  ],
  "display_color_vs_purchasable_color_policy": {
    "separation_rule": "display_color_name (e.g., 'White with Emerald & Gold Tibeb') is descriptive PDP text; purchasable_color_variant (e.g., 'WHT-EMR-TIBEB') is the SKU option key; color_family (['white', 'green', 'gold']) powers the approved اللون filter.",
    "prohibition": "Do not split two identical colorways into separate variants merely because two merchants typed different marketing adjectives ('Off-White' vs 'Ivory Cream')."
  },
  "anti_cartesian_product_enforcement": {
    "rule": "STRICTLY FORBIDDEN to auto-generate full Color × Size Cartesian products.",
    "implementation": "Catalog MDM and Merchant Offer APIs must accept an explicit sparse array of valid variant tuples `[(purchasable_color_variant, size_value, optional_inseam)]` with per-tuple existence validation. Inacti
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- راجع `../../common/compatibility_rules.json`.

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **Ethiopian Textile Import Conformity Assessment (ECAE / ESA)** ():  [`VERIFIED_EVIDENCE`]
- **Care Labeling & Fiber Composition Disclosure (ISO 3758:2023)** ():  [`PROPOSED`]
- **Children's Apparel Mechanical Safety (Ages 2–14)** ():  [`PROPOSED`]
- **Counterfeit & Trademark Enforcement** ():  [`PROPOSED`]
- **Secondhand / Used Apparel Hygiene & Condition Policy** ():  [`PROPOSED`]
- **Excluded Medical & Protective Claims** ():  [`APPROVED_BASELINE`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-05
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (608 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
