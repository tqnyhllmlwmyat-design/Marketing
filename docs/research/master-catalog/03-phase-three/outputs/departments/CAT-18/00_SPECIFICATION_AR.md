# CAT-18 | الكتب والقرطاسية (Books & Stationery) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-18` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** المجال، اللغة، المؤلف، المقاس حسب النوع.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 5 فئة L2، 2 فئة L3 اختيارية، 16 نوع منتج (`PT`)، 33 خاصية فريدة، 268 ربط خاصية محلول، 5 وسمًا، 4 مجموعة، 13 كلمة مفتاحية، 6 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-18-C0001` (L2 ← `CAT-18`): **الكتب المطبوعة** / Printed Books — Physical printed books across fiction, non-fiction, academic/textbooks, religious, children's, and reference works in Amharic, Afaan Oromo, Tigrigna, Arabic, English, and other languages.
- `CAT-18-S0001` (L3 ← `CAT-18-C0001`): **الكتب الدراسية والأكاديمية** / Academic & School Textbooks — Primary, secondary (Grades 1-12), university, medical, engineering, and exam-preparation printed textbooks.
- `CAT-18-S0002` (L3 ← `CAT-18-C0001`): **الروايات والأدب والكتب العامة** / Fiction, Non-Fiction & General Books — Trade fiction novels, biographies, business/self-development, history, religious texts, and children's storybooks.
- `CAT-18-C0002` (L2 ← `CAT-18`): **الدفاتر والورق والمذكرات** / Notebooks, Paper & Planners — Blank, ruled, or gridded paper products including school exercise books, spiral/hardcover notebooks, diaries, planners, and ISO 216 copy/printer paper (A3/A4/A5).
- `CAT-18-C0003` (L2 ← `CAT-18`): **أدوات الكتابة والتحديد** / Writing Instruments — Dry and enclosed-ink writing tools: ballpoint/gel/rollerball pens, graphite/mechanical/colored pencils, dry-erase markers, permanent markers, and highlighters.
- `CAT-18-C0004` (L2 ← `CAT-18`): **ملفات التنظيم والأرشفة** / Filing, Binders & Folders — Ring binders, lever-arch files, clear-pocket folders, document racks, and mechanical binding covers/combs for organizing physical sheets.
- `CAT-18-C0005` (L2 ← `CAT-18`): **مستلزمات المكتب والمدرسة** / School & Desk Stationery — Physical desk and school essentials: staplers, hole punches, paper cutters, office scissors, geometry sets, calculators, whiteboards, and pencil cases.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-18-000001` (**كتاب روائي وأدبي مطبوع** / Fiction & Literature Print Book — `CAT-18-S0002`): Printed novels, short story collections, poetry, and classic literature in physical paperback or hardcover format. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000002` (**كتاب غير روائي وتطوير ذاتي** / Non-Fiction & Business Print Book — `CAT-18-S0002`): Printed biography, history, economics, business, finance, and personal development books. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000003` (**كتاب مدرسي أو جامعي** / Academic & School Textbook — `CAT-18-S0001`): Curriculum textbooks, teacher guides, solution manuals, and university STEM/medical/business texts. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000004` (**كتاب ديني مطبوع** / Religious & Sacred Print Book — `CAT-18-S0002`): Printed sacred scriptures, theological commentaries, and devotional books in Amharic, Ge'ez, Arabic, Afaan Oromo, Tigrigna, or English. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000005` (**كتاب أطفال مطبوع** / Children's & Illustrated Print Book — `CAT-18-S0002`): Printed picture books, early readers, youth series (e.g., Diary of a Wimpy Kid), and printed activity/coloring books. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000006` (**قاموس أو مرجع مطبوع** / Dictionary & Reference Book — `CAT-18-S0001`): Printed bilingual/monolingual dictionaries (e.g., Amharic-English, Arabic-English, Afaan Oromo-English), atlases, and encyclopedias. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000007` (**دفتر مدرسي أو دفتر ملاحظات** / Exercise Book & Notebook — `CAT-18-C0002`): Ruled, squared/graph, or blank school exercise books (e.g., Sinerline PP) and spiral/stitched notebooks. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000008` (**مذكرة أو أجندة ومخطط** / Diary, Planner & Journal — `CAT-18-C0002`): Dated or undated executive diaries, academic planners (Gregorian or Ethiopian Calendar), and hardcover journals. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000009` (**ورق تصوير وطباعة وورق كرافت** / Copy, Printer & Specialty Paper — `CAT-18-C0002`): ISO 216 reams (A4, A3, A5 copy paper, 70-100 gsm), photo paper, thermal POS paper rolls, and kraft paper rolls ('ካኪ ወረቀት 140gsm'). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000010` (**قلم حبر جاف أو جل** / Ballpoint, Gel & Rollerball Pen — `CAT-18-C0003`): Enclosed-ink writing pens (ballpoint, gel, rollerball, fountain pen without loose bulk ink bottles) sold individually or in multi-packs. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000011` (**قلم رصاص أو ألوان خشبية** / Graphite, Mechanical & Colored Pencil — `CAT-18-C0003`): Wooden graphite pencils (HB, 2B, 2H), mechanical pencils with dry lead refills, and dry colored pencil sets. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000012` (**قلم سبورة أو تظليل وماركر** / Marker & Highlighter — `CAT-18-C0003`): Dry-erase whiteboard markers, fluorescent text highlighters, and permanent felt-tip markers (excluding loose refill solvent bottles EX-09). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000013` (**ملف أو حافظة مستندات** / Ring Binder, Folder & Document Organizer — `CAT-18-C0004`): Lever-arch binders, 2/4-ring binders, plastic/manila file folders, sheet protectors, and desktop document racks. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000014` (**دباسة أو خرامة أو مقص وقاطعة ورق** / Stapler, Punch, Scissors & Paper Cutter — `CAT-18-C0005`): Manual desk fastening and cutting hardware: staplers, metal staple pins, hole punches, manual A4 guillotine paper cutters, and office/student scissors. | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000015` (**آلة حاسبة أو طقم هندسة** / Calculator & Mathematical Geometry Set — `CAT-18-C0005`): Scientific/exam calculators (e.g., Casio fx-991EX/fx-991CW), desktop business calculators, and school math geometry kits (compass, protractor, set squares, ruler). | *مبرر الفصل:* خصائص ومتغيرات مستقلة
- `PT-18-000016` (**سبورة بيضاء أو مقلمة مدرسية** / Whiteboard, Notice Board & Pencil Case — `CAT-18-C0005`): Magnetic/non-magnetic dry-erase whiteboards, cork notice boards, and zippered/hard-shell student pencil cases. | *مبرر الفصل:* خصائص ومتغيرات مستقلة

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "mdm_separation": "For Printed Books, ISO 2108 mandates a separate ISBN for every distinct edition and binding format (Paperback vs Hardcover); therefore each ISBN-13 represents its own Master Product (or strictly linked ISBN-level variant if grouped under one Work ID without colliding ISBNs). For Stationery, one Master Product groups buyable variants such as Ink Color, Pack Quantity, Paper Size (A4/A5), or Ruling Type.",
  "allowed_variant_axes_by_family": [
    {
      "family": "Printed Books (PT-18-000001..000006)",
      "valid_axes": [
        "binding_type (only if each variant stores its own distinct ISBN-13)"
      ],
      "requires_separate_master_product_when": [
        "Different edition (e.g., 9th Ed vs 10th Ed of Robbins Pathology)",
        "Different language translation (e.g., Amharic vs English edition)",
        "Solutions manual vs main student textbook"
      ]
    },
    {
      "family": "Notebooks & Copy Paper (PT-18-000007..000009)",
      "valid_axes": [
        "size_by_type (A4/A5/A3)",
        "paper_weight_gsm",
        "paper_ruling_type",
        "page_or_sheet_count",
        "pack_quantity",
        "ink_or_lead_color"
      ]
    },
    {
      "family": "Writing Instruments (PT-18-000010..000012)",
      "valid_axes": [
        "ink_or_lead_color",
        "tip_or_lead_size_mm",
        "pencil_hardness_grade",
        "pack_quantity"
      ]
    },
    {
      "family": "Binders, Desk Hardware & Whiteboards (PT-18-000013..000016)",
      "valid_axes": [
        "size_by_type",
        "ink_or_lead_color",
        "binder_ring_or_spine_spec",
        "pack_quantity"
      ]
    }
  ],
  "invalid_cartesian_prevention": "Never merge Used/Secondhand textbooks onto a different edition's Master Product; condition ('New' vs 'Used') li
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `staples_fit_stapler`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `paper_fits_binder_or_cutter`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `lead_fits_mechanical_pencil`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)
- `marker_fits_whiteboard`:  →  (حقول المطابقة: ; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **Strict Exclusion of Digital Books, Audiobooks, PDFs & Courses (EX-11 / EX-12)** ():  [`EXCLUDED`]
- **Strict Exclusion of Liquid Glues, Adhesives, Art Paints & Correction Fluid (EX-09)** ():  [`EXCLUDED`]
- **ISBN-13 / ISBN-10 Check-Digit Validation & Anti-Piracy Copyright Screening** ():  [`CONDITIONAL_REVIEW`]
- **Sharp Stationery & Child Safety (Scissors, Paper Cutters, Compasses)** ():  [`PROPOSED`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-18
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (230 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
