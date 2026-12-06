# CAT-20 | الهدايا والمناسبات (Gifts & Occasions) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-20` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** المناسبة، المستفيد، النوع.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 4 فئة L2، 4 فئة L3 اختيارية، 15 نوع منتج (`PT`)، 31 خاصية فريدة، 249 ربط خاصية محلول، 7 وسمًا، 4 مجموعة، 14 كلمة مفتاحية، 7 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-20-C0001` (L2 ← `CAT-20`): **تغليف الهدايا والتعبئة** / Gift Wrapping & Packaging — Empty physical gift containers and wrapping accessories including rigid gift boxes, decorative baskets, gift bags, wrapping paper, tissue, ribbons, bows, and gift tags.
- `CAT-20-C0002` (L2 ← `CAT-20`): **بطاقات التهنئة والدعوات** / Greeting Cards & Invitations — Printed physical greeting cards, holiday cards, wedding and event invitation sets, and matching envelopes.
- `CAT-20-C0003` (L2 ← `CAT-20`): **مستلزمات الحفلات والاحتفالات** / Party & Celebration Supplies — Physical, non-hazardous celebration decorations, non-pressurized balloons, cake toppers, disposable party tableware, and wedding/event table decor.
- `CAT-20-S0001` (L3 ← `CAT-20-C0003`): **البالونات وزينة الحفلات** / Balloons, Banners & Party Decor — 
- `CAT-20-S0002` (L3 ← `CAT-20-C0003`): **أدوات مائدة الحفلات وزينة الكيك والأعراس** / Party Tableware, Cake Toppers & Wedding Decor — 
- `CAT-20-C0004` (L2 ← `CAT-20`): **أطقم الهدايا والتذكارات والدروع** / Gift Sets, Souvenirs & Awards — Component-compliant curated physical gift hampers, Ethiopian cultural handicrafts/souvenirs, celebratory keepsakes, plaques, and trophies.
- `CAT-20-S0003` (L3 ← `CAT-20-C0004`): **أطقم وصناديق الهدايا الجاهزة** / Curated Physical Gift Sets & Hampers — 
- `CAT-20-S0004` (L3 ← `CAT-20-C0004`): **التذكارات الثقافية والدروع والكؤوس** / Cultural Souvenirs, Keepsakes & Trophies — 

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-20-000001` (**صندوق وسلة هدايا فارغة** / Gift Box & Decorative Hamper Basket — `CAT-20-C0001`): Empty rigid cardboard, wooden, metal tin, or woven decorative baskets designed specifically for presenting gifts. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000002` (**حقيبة هدايا** / Gift Bag — `CAT-20-C0001`): Decorative paper, kraft, organza, or laminated gift bags with handles or drawstrings. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000003` (**ورق تغليف هدايا وورق مناديل زينة** / Wrapping Paper & Gift Tissue — `CAT-20-C0001`): Rolls or folded sheets of printed/foil gift wrapping paper and colored tissue paper for gift presentation. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000004` (**شرائط وفيونكات وبطاقات تعليق للهدايا** / Gift Ribbons, Bows & Gift Tags — `CAT-20-C0001`): Satin/grosgrain gift ribbons, pull-bows, decorative twine, and hang-tags/labels for gift wrapping. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000005` (**بطاقة تهنئة مطبوعة** / Physical Greeting Card — `CAT-20-C0002`): Folded or flat printed paper greeting cards (including 3D pop-up cards) for birthdays, graduations, Eid, and Ethiopian holidays (Enkutatash, Genna, Fasika, Timkat, Meskel). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000006` (**بطاقة دعوة مناسبات وأعراس** / Event & Wedding Invitation Card — `CAT-20-C0002`): Physical blank or pre-printed invitation cards, laser-cut wedding invitation sleeves, and matching RSVP envelopes. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000007` (**بالونات حفلات غير مضغوطة** / Non-Pressurized Party Balloons & Kits — `CAT-20-S0001`): Uninflated latex or foil (Mylar) decorative balloons and balloon arch kits sold strictly without pressurized gas cylinders. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000008` (**لافتات وأكاليل وزينة حفلات** / Party Banners, Garlands & Backdrops — `CAT-20-S0001`): Hanging celebration banners, bunting garlands, foil fringe curtains, paper pom-poms, and non-pyrotechnic paper confetti. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000009` (**زينة كيك وشموع أعياد ميلاد** / Cake Toppers & Birthday Candles — `CAT-20-S0002`): Non-edible acrylic/wooden/paper cake toppers, cupcake wrappers, and standard wax birthday number/spiral candles. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000010` (**أدوات مائدة حفلات للاستخدام الواحد** / Disposable Party Tableware — `CAT-20-S0002`): Themed disposable paper/plastic party plates, cups, napkins, straws, and disposable plastic party table covers. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000011` (**زينة طاولات ومستلزمات الأعراس** / Wedding & Event Table Decor — `CAT-20-S0002`): Physical event-only table decor sold as retail items: chair sashes, place card holders, ring pillows, artificial silk wedding boutonnieres, and wedding guestbooks. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000012` (**طقم هدايا مادي منسق (هامبر)** / Curated Physical Gift Set & Hamper — `CAT-20-S0003`): Pre-assembled gift boxes or hampers combining multiple compliant non-excluded physical items (e.g., mug + notebook + pen + greeting card in a gift box) verified at component level. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000013` (**تذكار وحرفة يدوية إثيوبية** / Ethiopian Cultural Handicraft & Souvenir — `CAT-20-S0004`): Physical decorative cultural souvenirs and traditional Ethiopian artisanal keepsakes (e.g., decorative miniature mesob, hand-carved wooden crosses, souvenir pottery/clay figurines, commemorative wall art). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000014` (**درع تكريم وكأس وميدالية** / Trophy, Plaque & Award Medal — `CAT-20-S0004`): Commemorative trophies, crystal/wooden appreciation plaques, and celebration award medals for graduations, corporate recognition, and personal milestones. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-20-000015` (**توزيعات مناسبات وهدايا تذكارية للضيوف** / Party & Wedding Favors — `CAT-20-S0004`): Bulk non-edible small keepsake favors distributed to guests at weddings, baby showers, graduations, and holiday gatherings. | *مبرر الفصل:* خصائص ومتغيرات مستقلة

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "allowed_variant_axes": [
    {
      "axis": "ATTR-20-004 (Color & Design Theme)",
      "applies_to": "All CAT-20 product types",
      "rule": "Use for colorways or holiday print motifs of the exact same physical box, bag, balloon pack, or banner."
    },
    {
      "axis": "ATTR-20-006 / ATTR-20-008 (Dimensions / Size Tier)",
      "applies_to": [
        "PT-20-000001",
        "PT-20-000002",
        "PT-20-000003",
        "PT-20-000007",
        "PT-20-000014"
      ],
      "rule": "Use for Small/Medium/Large gift boxes or 10-inch vs 18-inch balloons of the same model."
    },
    {
      "axis": "ATTR-20-007 (Pack Quantity) / ATTR-20-016 (Guest Serving Count)",
      "applies_to": [
        "PT-20-000002",
        "PT-20-000004",
        "PT-20-000006",
        "PT-20-000007",
        "PT-20-000010",
        "PT-20-000015"
      ],
      "rule": "Permitted for distinct retail pack counts (e.g., Pack of 10 vs Pack of 50)."
    },
    {
      "axis": "ATTR-20-010 (Printed Message Language) & ATTR-20-012 (Pre-Inscribed Text)",
      "applies_to": [
        "PT-20-000005",
        "PT-20-000006",
        "PT-20-000008",
        "PT-20-000009",
        "PT-20-000014"
      ],
      "rule": "Permitted when physical card/banner/plaque is identical except for Amharic, Arabic, or English printed greeting."
    }
  ],
  "split_to_new_master_product_triggers": [
    "Different component manifest in a Curated Gift Set (PT-20-000012) MUST be a separate Master Product.",
    "Different primary material (e.g., Wooden Gift Box vs Cardboard Gift Box; Latex Balloon vs Foil Mylar Balloon)."
  ],
  "exact_match_filter_rule": "AND across Occasion, Recipient, and Type must evaluate against the same master product/variant; OR applies within a single filter (e.g., Occasion = Wed
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `gift_box_to_contained_item_fit`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `greeting_card_to_envelope_fit`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `gift_set_component_eligibility_gate`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **** ():  [`APPROVED_BASELINE`]
- **** ():  [`PROPOSED`]
- **** ():  [`PROPOSED`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-20
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (399 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
