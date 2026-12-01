# أرشيف توحيد الفروع | DOC-0012
تاريخ الجرد: 2026-12-01. حالة الإجراء: مقترح حتى موافقة المالك ودمج طلب الانتقال في develop. لا يعد الأرشيف مرجعاً تشغيلياً ولا يفعّل أي متطلب مؤجل.

## خط الأساس
- المستودع: Marketing.
- main عند الجرد: [86daa2e6192f9683beae770151e75e376547ae4e](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/86daa2e6192f9683beae770151e75e376547ae4e).
- عدد ملفات main: 28؛ عدد الفروع القديمة غير main: 17. طلبات الدمج #1–#11 مدمجة فعلياً؛ لا طلب مفتوح عند بدء الجرد.
- مقارنة أشجار رؤوس الفروع: 22 زوجاً مختلفاً (مسار/Blob SHA) مقابل main؛ منها 6 نسخ من 5 وثائق ليست مساراتها موجودة على main، و16 نسخة تاريخية لملفات موجودة على main. لا يُستبدل أي ملف معتمد بنسخة أقدم.
- حافظنا على رؤوس الفروع القديمة كآباء لالتزام الانتقال المقترح، مع أرشفة الست نسخ الفريدة مباشرة في الشجرة. لا تدمج التغييرات القديمة في المسارات النشطة. عند اعتماد الانتقال يجب إبقاء النسب التاريخي عبر Merge Commit استثنائي لا Squash؛ بعد التحقق من وصول جميع الرؤوس من develop تصبح الفروع القديمة زائدة من حيث المراجع ويمكن للمالك حذفها.

## رؤوس الفروع المثبتة
| الفرع القديم | Commit SHA |
|---|---|
| `docs/0001-documentation-governance` | [`6ea299a80cbdf7cf1949bf71027459cd32414fba`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/6ea299a80cbdf7cf1949bf71027459cd32414fba) |
| `docs/0002-initial-reference-baseline` | [`f1c96e9c01e825eec7697d0e4ccf14857c8712a5`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/f1c96e9c01e825eec7697d0e4ccf14857c8712a5) |
| `docs/0003-temporary-provider-coverage-research` | [`0ccf8bedb9d7a021b4ae4efef1ef9036fcd3321d`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/0ccf8bedb9d7a021b4ae4efef1ef9036fcd3321d) |
| `docs/0004-technologies-inventory-order-routing` | [`981b97021f6c6edaa6553a73e0f9454aaf676707`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/981b97021f6c6edaa6553a73e0f9454aaf676707) |
| `docs/0005-product-classification` | [`e926d6c9d80e149c4aca624762fcb5d6e1f192bd`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/e926d6c9d80e149c4aca624762fcb5d6e1f192bd) |
| `docs/0005-product-classification-approval` | [`f3ce4cb3436d7d8a467ebcdc4c05a3de0403ce51`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/f3ce4cb3436d7d8a467ebcdc4c05a3de0403ce51) |
| `docs/0006-communication-protocol` | [`b3ea4c310c69a6b0394591e3914a73b313c0b828`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/b3ea4c310c69a6b0394591e3914a73b313c0b828) |
| `docs/0008-search-filter-sort` | [`1e6b9ea8ba9c892d57d9619c453ac36910c48640`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/1e6b9ea8ba9c892d57d9619c453ac36910c48640) |
| `docs/0008-search-filter-sort-approval` | [`e8087e4ce9602e36adb4ac8e124cdbc8c1e9397f`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/e8087e4ce9602e36adb4ac8e124cdbc8c1e9397f) |
| `docs/0009-languages-currencies` | [`b123ebc26cf426c82a1673ba6e09e2b74d9491d0`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/b123ebc26cf426c82a1673ba6e09e2b74d9491d0) |
| `docs/0009-languages-currencies-approval` | [`f50e955be9e2c316ba03d64471291be934844a2c`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/f50e955be9e2c316ba03d64471291be934844a2c) |
| `docs/0010-accounts-users-permissions` | [`b0eed5582be0088383347c004bcceea32f8d0138`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/b0eed5582be0088383347c004bcceea32f8d0138) |
| `docs/0010-accounts-users-permissions-approval` | [`ddf260559d565e3dae8b5355d985e961678ba9e0`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/ddf260559d565e3dae8b5355d985e961678ba9e0) |
| `docs/0011-central-product-catalog-mdm` | [`6e8fd37935d5946b04fd19fc963b740b72851402`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/6e8fd37935d5946b04fd19fc963b740b72851402) |
| `docs/0011-central-product-catalog-mdm-approval` | [`07fd3dc0fba8a3ce867ac9b5956bad20e4c94d14`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/07fd3dc0fba8a3ce867ac9b5956bad20e4c94d14) |
| `fix/0007-product-classification-approval` | [`e52b802b4916df074949c54caecbcd6a4d2e6bd6`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/e52b802b4916df074949c54caecbcd6a4d2e6bd6) |
| `fix/0007-product-classification-update` | [`a514606e4cdc49d521dfa1002992a70d42d60fb1`](https://github.com/tqnyhllmlwmyat-design/Marketing/commit/a514606e4cdc49d521dfa1002992a70d42d60fb1) |

## الوثائق الفريدة المؤجلة/المستبعدة
النصوص التالية محفوظة ببايتاتها الأصلية (Blob SHA مطابق). الروابط النسبية داخل النصوص التاريخية تشير إلى موقعها الأصلي؛ استخدم روابط المصدر المثبتة والوثائق النشطة أدناه. الحفظ لا يعني اعتماد التفعيل، ولا يغيّر القيود المعتمدة بالفعل.

| الدفعة | نسخة الأرشيف | الحالة | Blob SHA | المصدر المثبت |
|---|---|---|---|---|
| DOC-0005 | [product-classification-future.md](deferred/DOC-0005/product-classification-future.md) | النسخة الأولى التاريخية | `326e4749f36a901f4b68db076cf204d42efe0f96` | [الأصل](https://github.com/tqnyhllmlwmyat-design/Marketing/blob/e926d6c9d80e149c4aca624762fcb5d6e1f192bd/docs/requirements/product-classification-future.md) |
| DOC-0007 | [product-classification-future.md](deferred/DOC-0007/product-classification-future.md) | النسخة الأحدث من المقترح المؤجل | `42f0690de10f0037e6eb364b1ddf9007ae26d95d` | [الأصل](https://github.com/tqnyhllmlwmyat-design/Marketing/blob/a514606e4cdc49d521dfa1002992a70d42d60fb1/docs/requirements/product-classification-future.md) |
| DOC-0008 | [search-filter-sort-future.md](deferred/DOC-0008/search-filter-sort-future.md) | وظائف مستقبلية؛ القيود السلبية المعتمدة تبقى نافذة | `b682502a9ca608040ffab291b4a09c7eeb5541d3` | [الأصل](https://github.com/tqnyhllmlwmyat-design/Marketing/blob/1e6b9ea8ba9c892d57d9619c453ac36910c48640/docs/requirements/search-filter-sort-future.md) |
| DOC-0009 | [languages-currencies-future.md](deferred/DOC-0009/languages-currencies-future.md) | توسعات مؤجلة وشروط تنفيذية غير محسومة | `afdb2feed6057c6872fbd94ea95651d95a224c0b` | [الأصل](https://github.com/tqnyhllmlwmyat-design/Marketing/blob/b123ebc26cf426c82a1673ba6e09e2b74d9491d0/docs/requirements/languages-currencies-future.md) |
| DOC-0010 | [accounts-users-permissions-future.md](deferred/DOC-0010/accounts-users-permissions-future.md) | حفظ الاستبعادات؛ لا ميزات مستقبلية محددة | `ec13678e26495ab78218af81b244ffaf78e2dc67` | [الأصل](https://github.com/tqnyhllmlwmyat-design/Marketing/blob/b0eed5582be0088383347c004bcceea32f8d0138/docs/requirements/accounts-users-permissions-future.md) |
| DOC-0011 | [central-product-catalog-mdm-future.md](deferred/DOC-0011/central-product-catalog-mdm-future.md) | التصنيف الذكي والبحث الدلالي مؤجلان؛ القيود المعتمدة نافذة | `11cf2c6eb371bcba77d2800bae70194532021337` | [الأصل](https://github.com/tqnyhllmlwmyat-design/Marketing/blob/6e8fd37935d5946b04fd19fc963b740b72851402/docs/requirements/central-product-catalog-mdm-future.md) |

المراجع النشطة: [التصنيفات](../../docs/requirements/product-classification.md)، [البحث والتصفية](../../docs/requirements/search-filter-sort.md)، [اللغات والعملات](../../docs/requirements/languages-currencies.md)، [الحسابات والصلاحيات](../../docs/requirements/accounts-users-permissions.md)، [القاموس المركزي](../../docs/requirements/central-product-catalog-mdm.md). لا تحذف الأرشيف بعد تنظيف الفروع.

## شروط التنظيف
1. اعتماد PR الانتقال ونسخته الأخيرة صراحةً.
2. دمج يحفظ نسب الالتزام المقترح (Merge Commit استثنائي).
3. التحقق من تطابق main مع خط أساسه ومن وجود كل الملفات المعتمدة والأرشيف على develop ومن قابلية الوصول إلى رؤوس الفروع الـ17.
4. التأكد من عدم وجود PR مفتوح يعتمد على الفرع المطلوب حذفه أو تغييرات جديدة منذ الجرد. لا تعاد كتابة الرؤوس ولا تفرغ الملفات بعمليات حذف جماعي.
5. يحذف المالك الفروع القديمة فقط بعد تقرير التحقق النهائي؛ يبقى main وdevelop. لا حذف تلقائي للفرع الرئيسي أو فرع التطوير.