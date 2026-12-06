# التنفيذ والتدقيق — المرحلة الثالثة
DOC-0019 | فهرس للتاريخ والتنفيذ المحلي.

| المصدر | الوظيفة |
|---|---|
| [سجل التنفيذ](../outputs/execution_log.md) | خطوات العمل الأصلية |
| [build_phase3.py](../outputs/phase3_audit/build_phase3.py) و[enrich.py](../outputs/phase3_audit/enrich.py) | معالجة تاريخية؛ قد تعتمد مسارات البيئة الأصلية |
| [سجل الفروق](../outputs/phase3_audit/file_changes.csv) | قبل وبعد |
| [استعادة الخصائص](../outputs/phase3_audit/attribute_source_aliases.csv) | مصادر الخصائص والأسماء |
| [النطاق الصريح](../outputs/phase3_audit/explicit_scope_bindings.csv) و[النطاق المحجوز](../outputs/phase3_audit/held_scope_bindings.csv) | فصل العلاقات |
| [التطابق الخارجي](../outputs/phase3_audit/external_mapping_status.csv) | حالة التحقق |
| [المحرك](../outputs/engine/catalog_engine.py) و[سلامة القاموس](../outputs/engine/integrity.py) | نموذج محلي |
| [استيراد SQLite](../outputs/engine/build_staging.py) | إنشاء قاعدة مراجعة جديدة؛ ليس استعادة ثنائية للأصل |
| [الاختبارات](../outputs/tests/) و[النتائج](../outputs/qa/) | تحقق محلي |
| [الأدلة التاريخية](../outputs/phase3_audit/phase2_historical/) | لا تخلط نتائج II وIII |

لا تشغيل خارجي جديد أو اعتماد تنفيذ. لم يتم التحقق المستقل من كل مصدر خارجي أو كل تشغيل سابق. أصول السكربتات محفوظة دون تعديل؛ تشغيلها على نسخة عمل منفصلة فقط.

[فهرس المرحلة](../README.md)
