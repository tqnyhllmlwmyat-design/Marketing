# 00 — المرجعية الحاكمة
DOC-0016 | إحالات إلى الوثائق الأصلية دون نسخ.

الأساس الرسمي للمتطلبات: main عند `86daa2e6192f9683beae770151e75e376547ae4e`، والمرجع التكاملي المراجع لهذه الدفعة: develop عند `8e15b699e26f5ecb3ff7a385ef26645e0ea07e9c`. ملفات المتطلبات الخمسة متطابقة في المرجعين.

| المتطلب | المصدر | القرار |
|---|---|---|
| نطاق الإطلاق والتصنيفات | [القسم 01](../../../requirements/product-classification.md) | [ADR-0002](../../../decisions/ADR-0002-product-classification.md) |
| البحث والتصفية والفرز | [القسم 02](../../../requirements/search-filter-sort.md) | [ADR-0003](../../../decisions/ADR-0003-search-filter-sort.md) |
| اللغات والعملات | [القسم 03](../../../requirements/languages-currencies.md) | [ADR-0004](../../../decisions/ADR-0004-languages-currencies.md) |
| الحسابات والصلاحيات | [القسم 04](../../../requirements/accounts-users-permissions.md) | [ADR-0005](../../../decisions/ADR-0005-accounts-users-permissions.md) |
| القاموس المركزي | [القسم 05](../../../requirements/central-product-catalog-mdm.md) | [ADR-0006](../../../decisions/ADR-0006-central-product-catalog-mdm.md) |

20 قسم إطلاق معتمد وظيفيًا، والهيكل الهجين وضوابط القاموس واللغات والعملات والصلاحيات تبقى حاكمة. الأنواع والعقد والخصائص التفصيلية في الدراسة لم تعتمد تلقائيًا. [TECH-0001](../../../architecture/technologies/TECH-0001-sku-order-routing.md) مرجع تقني لا اعتماد لسياسة SKU أو توجيه المخزون. [المعتمد](../../../../معتمد/README.md) · [المؤجل](../../../../مؤجل/README.md) · [المستبعد](../../../../مستبعد/README.md) · [المستقبلي](../../../../مستقبلي/README.md).

[العودة](../README.md)
