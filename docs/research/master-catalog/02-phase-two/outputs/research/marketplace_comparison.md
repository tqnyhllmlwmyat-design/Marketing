# مقارنة المعايير والمنصات المرجعية العالمية (Global Standards & Marketplaces Comparison)

| المرجع / المنصة | الرابط الموثق | الدور في دراسة معتز | حدود النقل والالتزام بقرارات معتز |
|---|---|---|---|
| **Shopify Product Taxonomy** | https://github.com/Shopify/product-taxonomy | مرجع الشجرة الحديثة، الخصائص، والربط بين المستويات | لا ننسخ عمقها (4+ مستويات)؛ نقتصر على مستويين + ثالث اختياري |
| **Google Product Taxonomy** | https://support.google.com/merchants/answer/6324436?hl=en | معرّفات الفئات، قواعد `GTIN`/`MPN`/`item_group_id`، وحالات الأزياء | لا نعتمد فئاتها المستبعدة (الأغذية/الأدوية/الرقميات) |
| **GS1 GPC (v20261130) & GTIN** | https://gpc-browser.gs1.org/ | توحيد الـBricks والتمييز الصارم لمعرفات التجارة GTIN | لا نخترع أرقام GTIN؛ نطبق خوارزمية Check Digit فقط |
| **Amazon SP-API PTD** | https://developer-docs.amazon/sp-api/docs/product-type-definitions-api | نموذج JSON Schema الديناميكي ومتطلبات `allOf` الشرطية حسب النوع | لا نربط API فعليًا؛ نستخدم المفهوم الهندسي لمحرك الخصائص |
| **eBay Commerce Taxonomy** | https://developer.ebay.com/api-docs/buy/static/api-browse.html | نموذج Aspects وFitment التوافقي (خاصة CAT-14 السيارات) | مقتصر على الحالات القابلة للشحن والتوافق الصريح |
| **Algolia & Baymard** | https://baymard.com/research/ecommerce-product-lists | قواعد OR داخل الخاصية وAND بين الخصائص وتخفيف الفلاتر | دون تفعيل البحث الدلالي أو محرك التوصيات المؤجلين |
