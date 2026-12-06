# دليل القراءة الشخصية لمشروع معتز
DOC-0016 | 2026-12-06 | معتمد توثيقيًا عبر PR #16؛ لا قرار تجاري أو تقني جديد.

هذا مدخل للمالك والمراجع غير المتخصص في كل تفاصيل التنفيذ. اقرأ ما تحتاجه حسب هدفك، وليس كل ملفات المستودع.

## 1. اختر الفرع
- [develop](https://github.com/tqnyhllmlwmyat-design/Marketing/tree/develop): أحدث الدفعات المعتمدة فرديًا.
- [main](https://github.com/tqnyhllmlwmyat-design/Marketing/tree/main): آخر نسخة رسمية مستقرة.
- [Pull Requests](https://github.com/tqnyhllmlwmyat-design/Marketing/pulls): أعمال قيد المراجعة؛ ليست معتمدة بمجرد فتحها.

## 2. القراءة الأساسية — بالترتيب
1. [الفهرس العام](README.md).
2. [المعتمد](معتمد/README.md): ابدأ من هذا الفهرس.
3. [01 — التصنيفات ونطاق المنتجات](docs/requirements/product-classification.md).
4. [02 — البحث والتصفية والفرز](docs/requirements/search-filter-sort.md).
5. [03 — اللغات والعملات](docs/requirements/languages-currencies.md).
6. [04 — الحسابات والأدوار والصلاحيات](docs/requirements/accounts-users-permissions.md).
7. [05 — القاموس التجاري المركزي](docs/requirements/central-product-catalog-mdm.md).

هذه الوثائق الخمس تحدد المتطلبات المعتمدة، وليس اكتمال بناء السوق أو التحقق من كل مزود. عند الحاجة إلى تفسير قرار، اقرأ ADR المرتبط في الوثيقة.

## 3. اقرأ بحسب السؤال
| السؤال | المرجع |
|---|---|
| ماذا نبيع وماذا نستبعد؟ | [التصنيفات](docs/requirements/product-classification.md) و[المستبعد](مستبعد/README.md) |
| ما الذي نخطط له لاحقًا؟ | [المستقبلي](مستقبلي/README.md) و[المؤجل](مؤجل/README.md) |
| من شركاؤنا المحتملون؟ | [البنوك](docs/reference/banks.md)، [المحافظ](docs/reference/wallets.md)، [المناطق](docs/reference/geography.md)، [التوصيل](docs/reference/logistics.md) |
| ما نتيجة دراسة الكتالوج؟ | [دليل مراحل الكتالوج](docs/research/master-catalog/READING_GUIDE_AR.md) |
| أين أقرأ التكليف والنتائج الأصلية للمرحلة الأولى؟ | [فهرس المرحلة الأولى](docs/research/master-catalog/01-phase-one/README.md) — DOC-0017، معتمد للحفظ عبر #17 |
| أين أقرأ تدقيق المرحلة الثانية وتكليفها ومخرجاتها؟ | [فهرس المرحلة الثانية](docs/research/master-catalog/02-phase-two/README.md) — DOC-0018، معتمد للحفظ عبر #18 |
| أين أقرأ الإصلاحات والمحركات والاختبارات والقاعدة المرحلية؟ | [فهرس المرحلة الثالثة](docs/research/master-catalog/03-phase-three/README.md) — DOC-0019، حفظ مقترح؛ لا اعتماد إنتاجي |
| ماذا يحتاج موافقتي؟ | [قرارات المالك للكتالوج](docs/research/master-catalog/04-cross-phase-review/OWNER_DECISIONS.md) وطلبات الدمج المفتوحة |
| ماذا تغير؟ | [CHANGELOG](CHANGELOG.md) |
| كيف نعتمد التوثيق؟ | [سياسة التوثيق](docs/governance/DOCUMENTATION_POLICY.md) و[بروتوكول التواصل](docs/governance/COMMUNICATION_PROTOCOL.md) |
| كيف نحفظ حالات المحتوى؟ | [سياسة الحالات](docs/governance/CONTENT_STATUS_POLICY.md) |
| ما الخيارات التقنية للمخزون؟ | [TECH-0001](docs/architecture/technologies/TECH-0001-sku-order-routing.md) — مرجع دراسة، لا قرار تشغيل نهائي |

## 4. مستويات القراءة
- المستوى 1: الملخص التنفيذي والفهارس؛ لفهم النطاق والنتائج.
- المستوى 2: الوثائق الوظيفية والقرارات؛ عند مناقشة متطلب أو الموافقة عليه.
- المستوى 3: المواصفات الهندسية وعقود البيانات والاختبارات؛ عند التدقيق أو التطوير.
- المستوى 4: المخرجات الخام، CSV وJSON وPython وقواعد المراجعة والسجلات والبصمات؛ عند التحقق التفصيلي وإعادة الإنتاج.

لا يلزم قراءة AGENTS أو قوالب GitHub أو الأرشيف أو كل ملف بيانات يوميًا. لا تتخذ قرارًا من ملخص وحده إذا تعارض مع وثيقة معتمدة. الأرشيف تاريخ، والبحث ليس اعتمادًا للتنفيذ.

## 5. قبل الموافقة
اقرأ ملخص PR وملفاته ونطاق الموافقة والقيود وHEAD الأخير. موافقة حفظ الدراسة ليست موافقة على كل بياناتها أو تفعيلها، ولا تعني نشر إصدار. لا تُستبدل الفهارس الأربعة بهذا الدليل.

[العودة للفهرس](README.md)
