# منهجية البحث الواقعي والأدلة (Research Methodology)

1. **تثبيت الأساس المرجعي:** فحص الوثائق الخمس الأصلية عبر `verify_sources.py` (5/5 PASS) ومحاولة فحص المستودع الحي على GitHub (تعذر الوصول المباشر لكونه خاصًا، فتم الاعتماد على اللقطة المثبتة `main@86daa2e` مع التصريح بقيد الحداثة).
2. **تشغيل الوكلاء المتوازين:** توزيع الأقسام الـ20 على 10 وكلاء فعليين متوازين على دفعتين (10 أقسام لكل دفعة) مع بحث ويب فعلي (`google:search` / `google:browse`) في المصادر الأولية: Shopify Product Taxonomy (2026-02), Google Product Taxonomy, GS1 GPC (v20261130), Amazon SP-API, eBay Taxonomy, Algolia, Baymard, مواصفات المصنّعين، والسوق الإثيوبي (`jiji.com.et` ومصنّعين إثيوبيين)، والجهات التنظيمية الإثيوبية (NBE, ECA, IES, EFDA, MoTRI).
3. **التصنيف والحالات الصريحة:** فصل `APPROVED_BASELINE` عن `VERIFIED_EVIDENCE` و`PROPOSED` و`NEEDS_VERIFICATION` و`DEFERRED` و`EXCLUDED`.
