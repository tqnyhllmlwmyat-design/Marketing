# مسار القراءة — مراحل الكتالوج التجاري
DOC-0016 (معتمد توثيقيًا عبر #16)؛ أصول المرحلة الأولى معتمدة للحفظ عبر #17؛ أصول المرحلة الثانية معتمدة للحفظ عبر #18؛ الثالثة مقترحة في DOC-0019 | قراءة بشرية؛ لا اعتماد ضمني.

## المسار المختصر
1. اقرأ [الأساس المعتمد](00-baseline/README.md) لمعرفة الحدود التي تحكم الدراسة.
2. اقرأ [المرحلة الأولى](01-phase-one/README.md) لمعرفة ما بدأناه.
3. اقرأ [المرحلة الثانية](02-phase-two/README.md) لمعرفة لماذا أعدنا التدقيق.
4. اقرأ [المرحلة الثالثة](03-phase-three/README.md) لمعرفة ما أصلحناه فعليًا وما بقي.
5. اقرأ [مصفوفة التطور](04-cross-phase-review/EVOLUTION_MATRIX.md) و[الفجوات](04-cross-phase-review/OPEN_ISSUES.md).
6. استخدم [قرارات المالك](04-cross-phase-review/OWNER_DECISIONS.md) عند المراجعة.
7. اقرأ [تكامل الموقع](05-website-integration/README.md) فقط عند الانتقال إلى تطوير الواجهات.

## القراءة التخصصية

أصول المرحلة الثالثة: [الملخص التنفيذي](03-phase-three/outputs/EXECUTIVE_SUMMARY_AR.md)، [الفجوات](03-phase-three/outputs/phase3_audit/OPEN_REVIEW_AR.md)، [المحرك](03-phase-three/outputs/engine/)، [التحقق والاستعادة](03-phase-three/review/README.md).

أصول المرحلة الثانية: [التلقين الرئيسي](02-phase-two/inputs/MUTAZ_PHASE2_KIT/PHASE2_MASTER_PROMPT_AR.md)، [الملخص التنفيذي](02-phase-two/outputs/EXECUTIVE_SUMMARY_AR.md)، [المراجعة وإعادة التحقق](02-phase-two/review/README.md).

أصول المرحلة الأولى في [فهرس الأرشيف](01-phase-one/README.md) ضمن DOC-0017: [التلقين الأصلي](01-phase-one/inputs/Marketing_AI_Research_Kit/MASTER_PROMPT_AR.md)، [الملخص التنفيذي الأصلي](01-phase-one/outputs/EXECUTIVE_SUMMARY_AR.md)، [مراجعة التوثيق](01-phase-one/review/README.md).
| الهدف | الملفات الأصلية داخل الحزمة |
|---|---|
| المتطلبات والتتبع | baseline/ |
| تفاصيل قسم تجاري | departments/CAT-xx/ و00_SPECIFICATION_AR.md |
| بيانات القاموس | common/؛ CSV وJSON |
| التحقق والمطابقة والبحث | engine/ في المرحلة الثالثة |
| الاختبارات | tests/ وqa/ |
| الأدلة والمصادر | research/ وaudit/ |
| الفجوات والإصلاحات | phase3_audit/ وdelivery/ |
| طريقة الاستيراد | staging/ وengine/build_staging.py |
| التلقينات | ملف المرحلة الأولى MASTER_PROMPT_AR.md والثانية PHASE2_MASTER_PROMPT_AR.md؛ الثالثة تكليف مباشر، لا تلقين مستقل سابق مثبت |

الجدول يعرض المسارات الداخلية للمصادر التاريخية؛ أصول المرحلة الأولى موجودة في مجلدها المخصص ضمن DOC-0017، وأصول المرحلة الثانية في DOC-0018، والثالثة في DOC-0019 مع حفظ القاعدة بأجزاء ثنائية قابلة للاستعادة. لا تحتاج إلى قراءة كل سجل أو تشغيل كل سكربت لفهم الدراسة. عند اتخاذ قرار تجاري اقرأ الوثيقة الوظيفية والأدلة ذات الصلة.

[فهرس الدراسة](README.md) · [دليل المشروع العام](../../../READING_GUIDE_AR.md)
