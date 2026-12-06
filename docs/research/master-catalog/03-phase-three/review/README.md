# المراجعة والاستعادة — DOC-0019
هذه الدفعة تحفظ الأصول وتتحقق منها؛ لا تعتمد التنفيذ.

## النتائج
- 499/499 بصمة Manifest الأصلي، و403/403 للمرحلة الثانية و42/42 من اللقطة التاريخية.
- 618 فحصًا واختبارًا ناجحًا (497 شكل خاصية، 47 وظيفيًا، 37 سلامة، 13 طفرة، 24 حالة تعاقدية محلية)؛ 131 حالة تفصيلية غير منفذة.
- SQLite الأصلي: integrity_check=ok، foreign_key_check=0 مخالفات. إعادة الاستيراد أعطت الأعداد نفسها وبصمة مختلفة؛ لا نستبدل الأصل.
- فحص نمطي محدود للخصوصية لم يرصد أنماط المفاتيح والرموز والبريد وأسرار الإعدادات، ليس تدقيقًا شاملًا أو ترخيصًا للنشر.
- [نتيجة إعادة التحقق المحلية](LOCAL_VERIFICATION.json)، [نتائج المرحلة الأصلية](../outputs/qa/phase3_test_results.json)، [الحالات التفصيلية](../outputs/phase3_audit/edge_case_status.csv).

## حفظ SQLite واستعادته
تعذر رفع الملف الأصلي 31,526,912 بايت كـGit blob واحد بسبب خطأ نقل h2، وأكد API عدم وجوده. حُفظ تيار DEFLATE ثنائي بلا فقد في [ستة أجزاء](staging-parts/)؛ [بيان الأجزاء](STAGING_PARTS.json) يثبت طول كل جزء وبصمتيه، وبصمتي الأصل. الأجزاء ليست ملفات SQLite مستقلة ولا ZIP. بعد تنزيل الفرع، من جذر المستودع (Python 3.10+):
```sh
python3 -B docs/research/master-catalog/03-phase-three/review/verify_originals.py
python3 -B docs/research/master-catalog/03-phase-three/review/verify_originals.py --restore
python3 -B docs/research/master-catalog/03-phase-three/outputs/verify_package.py
```
الأمر الأول يتحقق من 499 ملفًا والأجزاء والقاعدة المستعادة مؤقتًا دون تعديل الشجرة. الثاني ينشئ الأصل في outputs/staging/MUTAZ_PHASE3_STAGING.sqlite عند غيابه فقط؛ لا يستبدل ملفًا موجودًا. الثالث يفحص Manifest الأصلي بعد الاستعادة. جُربت الأوامر الثلاثة على نسخة محلية تحاكي الشجرة، ونجحت. تطابق بصمات أجزاء Git الستة وبصمة سكربت الاستعادة مع النسخ المحلية المختبرة. SHA-256 الأصل:
`20aeef6ddc4437e60746928d6923895b35db15784c128c5e538984509a5aeba3`.

## الاختبارات والحدود
لتشغيل المحرك محليًا انسخ outputs المستعاد إلى مجلد مؤقت، ثم شغل:
```sh
python3 -B tests/run_phase3_tests.py
python3 -B tests/run_phase3_edge_cases.py
python3 -B engine/build_staging.py review_rebuilt.sqlite
```
لا تستخدم --write-report فوق الأصل. لا تدّع أن نتائج الفحوص المحلية إثبات تشغيل السوق. [الفجوات والبوابات الأصلية](../outputs/phase3_audit/OPEN_REVIEW_AR.md) تتضمن 5101 علاقة محجوزة، 35 نوعًا حدوديًا، 307 مطابقة غير متحققة، مراجعة أمهرية أصلية، 136 مجموعة مرادفات قديمة، و131 اختبارًا متبقيًا. لا تعديل لها في دفعة الحفظ.

[جرد الأصول](../ORIGINAL_FILE_INDEX.json) · [أداة التحقق](verify_originals.py) · [فهرس المرحلة](../README.md)
