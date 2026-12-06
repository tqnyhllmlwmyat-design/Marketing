# CAT-08 | الساعات والمجوهرات (Watches & Jewelry) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-08` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** النوع، الجنس، الخامة.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 8 فئة L2، 3 فئة L3 اختيارية، 15 نوع منتج (`PT`)، 33 خاصية فريدة، 261 ربط خاصية محلول، 8 وسمًا، 5 مجموعة، 13 كلمة مفتاحية، 6 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-08-C0001` (L2 ← `CAT-08`): **ساعات اليد** / Wristwatches — Traditional physical wrist-worn timepieces powered by quartz, mechanical/automatic, or solar movements (analog, digital, ana-digi, chronograph, dress, and sport).
- `CAT-08-S0001` (L3 ← `CAT-08-C0001`): **ساعات تناظرية وكلاسيكية** / Analog & Dress Watches — Traditional hand-driven quartz and dress wristwatches without chronograph sub-dials or digital LCD panels.
- `CAT-08-S0002` (L3 ← `CAT-08-C0001`): **ساعات ميكانيكية وأوتوماتيكية** / Mechanical & Automatic Watches — Mainspring-powered self-winding (automatic) and manual-wind horological wristwatches.
- `CAT-08-S0003` (L3 ← `CAT-08-C0001`): **ساعات رقمية ورياضية وكرونوغراف** / Digital, Sport & Chronograph Watches — Stopwatch/chronograph watches, shock-resistant digital and analog-digital sport watches, and dive-rated non-smart watches.
- `CAT-08-C0002` (L2 ← `CAT-08`): **أحزمة وصناديق الساعات** / Watch Straps, Boxes & Accessories — Physical replacement bands, watch storage boxes, travel rolls, and automatic watch winders for traditional wristwatches.
- `CAT-08-C0003` (L2 ← `CAT-08`): **الخواتم** / Rings — Fine precious-metal, gemstone, wedding/engagement, traditional Ethiopian Mera, and fashion finger rings.
- `CAT-08-C0004` (L2 ← `CAT-08`): **القلائد والسلاسل والتعليقات** / Necklaces, Chains & Pendants — Neck-worn fine and fashion jewelry including standalone chains, chokers, lockets, and pendants/charms (including Ethiopian traditional cross pendants).
- `CAT-08-C0005` (L2 ← `CAT-08`): **الأساور والخلاخيل** / Bracelets, Bangles & Anklets — Wrist-worn and ankle-worn fine and fashion jewelry including chain bracelets, tennis bracelets, cuffs, rigid bangles, and anklets.
- `CAT-08-C0006` (L2 ← `CAT-08`): **الأقراط** / Earrings — Fine and fashion ear jewelry including studs, hoops, drops, dangles, ear cuffs, and clip-on earrings.
- `CAT-08-C0007` (L2 ← `CAT-08`): **أطقم المجوهرات** / Jewelry Sets — Coordinated multi-piece matching jewelry sets (e.g., necklace + earrings + ring/bracelet), including bridal sets and Ethiopian traditional festival/Ashenda sets.
- `CAT-08-C0008` (L2 ← `CAT-08`): **البروشات ومنظمات المجوهرات** / Fine Brooches & Jewelry Storage — Precious-metal or gemstone brooches/lapel pins and dedicated physical jewelry boxes, trays, and travel organizers.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-08-000001` (**ساعة يد كوارتز تناظرية** / Analog Quartz Wristwatch — `CAT-08-S0001`): Battery- or solar-powered wristwatch displaying time via physical hour/minute hands without chronograph sub-dials. | *مبرر الفصل:* Distinct movement/power model (battery/solar quartz) and simpler feature schema compared to mechanical/automatic and chronograph watches.
- `PT-08-000002` (**ساعة يد ميكانيكية أو أوتوماتيكية** / Mechanical & Automatic Wristwatch — `CAT-08-S0002`): Mainspring-driven horological wristwatch wound either automatically by wrist motion (rotor) or manually via the crown. | *مبرر الفصل:* Requires horological attributes (caliber, power reserve, caseback exhibition, watch winder compatibility) inapplicable to battery quartz.
- `PT-08-000003` (**ساعة يد رقمية أو هجينة رياضية** / Digital & Ana-Digi Sport Wristwatch — `CAT-08-S0003`): Traditional digital LCD/LED or analog-digital rugged sport wristwatch (e.g., shock-resistant G-Shock, kids digital sport watch) without smartwatch OS/apps. | *مبرر الفصل:* Distinct display, shock resistance (ISO 1413), backlight, world time/alarm attributes, and boundary verification against CAT-01 smartwatches.
- `PT-08-000004` (**ساعة يد كرونوغراف** / Chronograph Wristwatch — `CAT-08-S0003`): Wristwatch combining timekeeping with an independent stopwatch complication (pushers, sub-dials, and optional tachymeter bezel). | *مبرر الفصل:* High local demand on Jiji Ethiopia and distinct pusher/complication/sub-dial attributes.
- `PT-08-000005` (**حزام أو سوار ساعة بديل** / Replacement Watch Strap & Bracelet — `CAT-08-C0002`): Detachable leather, metal link, silicone, resin, or woven NATO watch band for traditional wristwatches. | *مبرر الفصل:* Driven by lug width (mm), lug interface type (straight vs integrated), spring-bar/quick-release mechanism, and clasp type.
- `PT-08-000006` (**صندوق ساعات أو جهاز تدوير ساعات** / Watch Box, Travel Roll & Winder — `CAT-08-C0002`): Protective multi-slot watch storage box, travel roll, or motorized watch winder for automatic wristwatches. | *مبرر الفصل:* Defined by slot count, pillow width/max case diameter, exterior material, and (for winders) power source & TPD setting.
- `PT-08-000007` (**خاتم** / Ring — `CAT-08-C0003`): Circular finger band in precious metal (18K/21K/24K gold, 925 silver) or fashion alloys, including wedding, engagement, promise, signet, and Ethiopian Mera rings. | *مبرر الفصل:* Requires ISO 8653 / US / UK / EU ring sizing, band width, metal purity/hallmark, and optional gemstone 4Cs.
- `PT-08-000008` (**قلادة أو سلسلة عنق** / Necklace & Chain — `CAT-08-C0004`): Fine or fashion chain, choker, locket necklace, beaded necklace, or gemstone necklace worn around the neck. | *مبرر الفصل:* Requires chain length (cm), chain link style/thickness (mm), clasp type, metal purity, and pendant compatibility.
- `PT-08-000009` (**تعليقة أو دلاية (بما في ذلك الصليب الإثيوبي)** / Pendant & Charm — `CAT-08-C0004`): Standalone hanging ornament attached to a necklace chain or charm bracelet, including traditional Ethiopian cross (Meskel / መስቀል) pendants and lockets. | *مبرر الفصل:* Sold independently from chains; requires bail inner diameter for chain-thickness compatibility.
- `PT-08-000010` (**سوار أو بنجري** / Bracelet & Bangle — `CAT-08-C0005`): Flexible link/chain/beaded/tennis bracelet or rigid cuff/bangle worn on the wrist. | *مبرر الفصل:* Requires wrist circumference / length (cm) or inner bangle diameter (mm) and clasp/closure type.
- `PT-08-000011` (**قرط أذن** / Earring — `CAT-08-C0006`): Pair or single ear ornament including stud, hoop, drop/dangle, huggie, and clip-on styles in precious or hypoallergenic fashion metals. | *مبرر الفصل:* Requires backing/fastening mechanism (push-back, screw-back, lever-back, clip-on) and pierced vs non-pierced indicator.
- `PT-08-000012` (**خلخال** / Anklet — `CAT-08-C0005`): Fine or fashion chain, beaded, or charm ornament worn around the ankle. | *مبرر الفصل:* Distinct ankle-length sizing (typically 22-27 cm) and observed as a dedicated local listing type on Jiji Ethiopia ('የእግር ጌጥ').
- `PT-08-000013` (**طقم مجوهرات متكامل** / Jewelry Set — `CAT-08-C0007`): Matched multi-piece jewelry ensemble (2 to 5+ pieces: necklace, earrings, bracelet, ring) including bridal sets and Ethiopian Ashenda traditional sets. | *مبرر الفصل:* Largest jewelry segment observed on Jiji Ethiopia (285 sets); requires piece count and included-components breakdown.
- `PT-08-000014` (**بروش أو دبوس فاخر** / Fine Brooch & Gemstone Lapel Pin — `CAT-08-C0008`): Decorative precious-metal or gemstone-set pin worn on garments; non-precious apparel pins and cufflinks route to CAT-09. | *مبرر الفصل:* Requires pin-clasp type, metal purity, and gemstone specification while enforcing clean boundary with CAT-09.
- `PT-08-000015` (**صندوق أو منظم مجوهرات** / Jewelry Box & Organizer — `CAT-08-C0008`): Physical lined case, multi-tier box, or travel pouch designed specifically to store and protect rings, necklaces, earrings, and bracelets. | *مبرر الفصل:* Defined by compartment/tier count, exterior/lining material, and dimensions rather than wearable sizing.

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "mdm_separation": "One Master Product represents a single watch model family or jewelry design. Variants represent buyable customer-selectable options. Merchant offers (ETB/USD price, stock, condition New/Used, merchant SKU, warranty, hallmark proof) attach to specific variants without duplicating the master product.",
  "allowed_variant_axes_by_family": [
    {
      "family": "Wristwatches (PT-08-000001..000004)",
      "valid_axes": [
        "primary_dial_or_metal_color",
        "strap_material",
        "case_diameter_mm"
      ],
      "requires_separate_master_product_when": [
        "Movement changes (e.g., Tissot PRX Quartz vs Tissot PRX Powermatic 80 Automatic vs PRX Chronograph)",
        "Distinct manufacturer reference/MPN with different complication set (e.g., Casio GA-2100 battery vs GA-B2100 Tough Solar/Bluetooth)"
      ]
    },
    {
      "family": "Watch Straps (PT-08-000005)",
      "valid_axes": [
        "lug_width_mm",
        "primary_dial_or_metal_color",
        "strap_material"
      ],
      "requires_separate_master_product_when": [
        "Lug interface changes (standard straight spring-bar vs proprietary curved/integrated Tissot PRX quick-release)"
      ]
    },
    {
      "family": "Rings (PT-08-000007)",
      "valid_axes": [
        "ring_size",
        "primary_dial_or_metal_color",
        "precious_metal_fineness",
        "gemstone_carat_weight"
      ],
      "requires_separate_master_product_when": [
        "Setting design or base metal class changes fundamentally (e.g., Solid 18K Gold vs Fashion Gold-Plated Stainless Steel must never share one master product)"
      ]
    },
    {
      "family": "Necklaces, Bracelets & Anklets (PT-08-000008, 000010, 000012)",
      "valid_axes": [
        "chain_bracelet_length_cm",
 
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `strap_fits_watch`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `winder_fits_watch`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `box_fits_watch`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `pendant_fits_chain`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `ring_size_conversion_equivalence`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **Ethiopian Precious Minerals Licensing & Hallmarking (Conditional Review)** ():  [`CONDITIONAL_REVIEW`]
- **Exclusion of Liquid Jewelry & Watch Cleaning Chemicals (EX-06)** ():  [`EXCLUDED`]
- **Luxury Watch Counterfeit Prevention & Brand Authorization** ():  [`CONDITIONAL_REVIEW`]
- **Button-Cell / Silver-Oxide Watch Batteries & Shipping Safety** ():  [`CONDITIONAL_REVIEW`]
- **Precious Metal Fineness & Gemstone Truth-in-Labeling** ():  [`PROPOSED`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-08
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (298 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
