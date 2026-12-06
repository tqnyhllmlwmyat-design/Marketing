# CAT-10 | الأثاث (Furniture) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-10` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** الخامة، الأبعاد، اللون.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 6 فئة L2، 4 فئة L3 اختيارية، 18 نوع منتج (`PT`)، 32 خاصية فريدة، 276 ربط خاصية محلول، 7 وسمًا، 4 مجموعة، 14 كلمة مفتاحية، 7 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-10-C0001` (L2 ← `CAT-10`): **أثاث غرفة المعيشة** / Living Room Furniture — Seating, media consoles, center tables, and shelving designed for living rooms and family reception areas.
- `CAT-10-S0001` (L3 ← `CAT-10-C0001`): **الكنب ومقاعد الجلوس** / Sofas & Living Room Seating — 
- `CAT-10-S0002` (L3 ← `CAT-10-C0001`): **طاولات ووحدات التلفاز والرفوف** / Living Room Tables, TV Stands & Shelving — 
- `CAT-10-C0002` (L2 ← `CAT-10`): **أثاث غرفة النوم** / Bedroom Furniture — Adult and youth sleeping furniture and bedroom clothing storage, excluding infant cribs (CAT-17) and bed linens (CAT-11).
- `CAT-10-S0003` (L3 ← `CAT-10-C0002`): **الأسرّة والمراتب** / Beds & Mattresses — 
- `CAT-10-S0004` (L3 ← `CAT-10-C0002`): **خزائن وتخزين غرفة النوم** / Bedroom Storage & Vanities — 
- `CAT-10-C0003` (L2 ← `CAT-10`): **أثاث غرفة الطعام** / Dining Room Furniture — Dining tables, dining sets, dining chairs, and bar/counter stools for residential and hospitality dining spaces.
- `CAT-10-C0004` (L2 ← `CAT-10`): **أثاث المكاتب** / Office Furniture — Work desks, study tables, ergonomic and executive office seating, workstations, and lockable filing cabinets.
- `CAT-10-C0005` (L2 ← `CAT-10`): **أثاث الحدائق والشرفات** / Outdoor & Patio Furniture — Weather-resistant seating, tables, and patio sets designed for gardens, balconies, verandas, and outdoor cafes.
- `CAT-10-C0006` (L2 ← `CAT-10`): **أثاث المداخل والتخزين العام** / Entryway & Storage Cabinets — Freestanding shoe cabinets, entryway benches, sideboards/buffets, and heavy-duty freestanding utility or condominium kitchen cabinets.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-10-000001` (**كنبة وطقم كنب** / Sofa & Sectional — `CAT-10-S0001`): Multi-seat upholstered sofas, L-shaped/U-shaped sectionals, sofa beds, and framed Arabian Majlis seating sets sold as finished physical furniture units. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000002` (**كرسي صالة ومقعد فردي** / Armchair & Accent Chair — `CAT-10-S0001`): Single-person living room seating including armchairs, recliners, lounge chairs, and rocking chairs. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000003` (**طاولة قهوة وطاولة وسط** / Coffee Table & Center Table — `CAT-10-S0002`): Low tables placed in front of or beside living room seating, including nesting coffee tables and end tables. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000004` (**طاولة ووحدة تلفاز** / TV Stand & Media Console — `CAT-10-S0002`): Floor-standing or modular furniture units engineered to support television screens and media equipment. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000005` (**مكتبة ورفوف كتب** / Bookshelf & Bookcase — `CAT-10-S0002`): Freestanding multi-tier open or glass-door shelving units designed for books and display items. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000006` (**سرير وهيكل سرير** / Bed Frame — `CAT-10-S0003`): Residential adult and youth bed frames including platform beds, upholstered storage beds, and bunk beds. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000007` (**مرتبة سرير** / Mattress — `CAT-10-S0003`): Non-medical residential sleeping mattresses including high-density polyurethane foam, extra bonded foam, memory foam, and spring mattresses. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000008` (**خزانة ملابس (دولاب)** / Wardrobe & Armoire — `CAT-10-S0004`): Freestanding tall cabinets with hanging rods, shelves, and hinged or sliding doors for clothing storage. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000009` (**طاولة جانبية للسرير (كومودينو)** / Nightstand & Bedside Table — `CAT-10-S0004`): Compact low bedside tables with drawers or open shelves placed adjacent to a bed. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000010` (**تسريحة وخزانة أدراج** / Dresser & Chest of Drawers — `CAT-10-S0004`): Multi-drawer bedroom chests and bedroom dressing tables (vanities) with or without integrated mirrors. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000011` (**طاولة طعام وطقم سفرة** / Dining Table & Dining Set — `CAT-10-C0003`): Standalone dining tables and multi-piece dining table-and-chair sets for home or cafe dining. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000012` (**كرسي طعام ومقعد بار** / Dining Chair & Bar Stool — `CAT-10-C0003`): Chairs and elevated stools designed for dining tables, kitchen counters, and cafes. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000013` (**مكتب وطاولة دراسة** / Office & Study Desk — `CAT-10-C0004`): Worksurfaces for home study, corporate offices, and team workstations, including writing desks, computer desks, and executive desks. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000014` (**كرسي مكتب مريح (إرجونوميك)** / Ergonomic & Office Chair — `CAT-10-C0004`): Task, secretarial, managerial, executive, and guest office seating with ergonomic support, casters, or cantilever bases. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000015` (**خزانة ملفات مكتبية** / Filing Cabinet & Office Storage — `CAT-10-C0004`): Vertical, lateral, and mobile pedestal steel or wood cabinets for storing office documents and folders. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000016` (**طقم ومقاعد حدائق وشرفات** / Outdoor Seating & Patio Set — `CAT-10-C0005`): Weather- and UV-resistant outdoor chairs, patio tables, rattan lounge sets, and garden benches. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000017` (**خزانة أحذية ومقعد مدخل** / Shoe Cabinet & Entryway Bench — `CAT-10-C0006`): Freestanding entryway storage cabinets, shoe racks with cabinet frames, console tables, and entryway storage benches. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-10-000018` (**خزانة تخزين وبوفيه** / Storage Cabinet & Sideboard — `CAT-10-C0006`): Freestanding multi-purpose storage cabinets, dining buffets/sideboards, and standalone condominium kitchen cabinets sold as ready physical units. | *مبرر الفصل:* خصائص ومتغيرات مستقلة

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "allowed_variant_axes": [
    {
      "axis": "ATTR-10-004 (Color)",
      "applies_to": "All CAT-10 product types",
      "rule": "Use for distinct finish or upholstery color options of the exact same structural model."
    },
    {
      "axis": "ATTR-10-015 (Standard Bed / Mattress Size) & ATTR-10-016 (Mattress Thickness)",
      "applies_to": [
        "PT-10-000006",
        "PT-10-000007"
      ],
      "rule": "Valid combinations only (e.g., 120×190 cm, 150×190 cm, 180×200 cm); prohibit invalid Cartesian products."
    },
    {
      "axis": "ATTR-10-009 (Dimensions L×W×H) & ATTR-10-014 (Seating Capacity)",
      "applies_to": [
        "PT-10-000001",
        "PT-10-000004",
        "PT-10-000011",
        "PT-10-000013",
        "PT-10-000016"
      ],
      "rule": "Use when the same design line is offered in multiple lengths or seat counts (e.g., 4-seater vs 6-seater dining table; 120cm vs 150cm desk)."
    },
    {
      "axis": "ATTR-10-003 (Upholstery Material)",
      "applies_to": [
        "PT-10-000001",
        "PT-10-000002",
        "PT-10-000012",
        "PT-10-000014"
      ],
      "rule": "Permitted only when frame geometry is identical (e.g., Mesh vs PU Leather of same chair model)."
    }
  ],
  "split_to_new_master_product_triggers": [
    "Different primary structural material class (e.g., Solid Wanza Wood bed vs Steel Bunk Bed).",
    "Different core product type (e.g., Standalone Dining Table vs 7-Piece Dining Set with Chairs).",
    "Different mattress core technology (e.g., Extra Bonded Foam vs Pocket Spring)."
  ],
  "offer_level_non_variants": [
    "Condition (New vs Used — merchant offer attribute, not a master variant)",
    "Merchant warranty duration, delivery fee, stock location (Addis Ababa sub-city/region), and assembly le
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `mattress_to_bed_frame_fit`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `tv_stand_to_tv_screen_fit`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `dining_chair_to_dining_table_clearance`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `office_chair_to_desk_clearance`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **** ():  [`VERIFIED_EVIDENCE`]
- **** ():  [`PROPOSED`]
- **** ():  [`PROPOSED`]
- **** ():  [`PROPOSED`]
- **** ():  [`APPROVED_BASELINE`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-10
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (510 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
