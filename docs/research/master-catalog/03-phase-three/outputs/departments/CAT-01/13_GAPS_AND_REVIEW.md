# CAT-01 | الفجوات التنظيمية والترجمات والمراجعة

## 1. القيود التنظيمية والسلامة الخاصة بالقسم
- **Telecommunications Equipment Type Approval in Ethiopia** (Ethiopian Communications Authority (ECA) — Communications Service Proclamation No. 1148/2019, Article 23): Flag all cellular and RF-transmitting devices as subject to ECA Equipment Type Approval (የቴክኒክ ብቃት ማረጋገጫ ምስክር ወረቀት). Store eca_type_approval_code at Master Product/Variant level and require merchant compliance declaration before publishing high-volume imports. [`mandatory_compliance_flag`]
- **Lithium-Ion Battery Transport & Packaging Restrictions** (IATA Lithium Battery Guidance Document (UN 3480 PI 965 & UN 3481 PI 966/967)): Classify standalone power banks and replacement batteries as UN 3480 (forbidden on passenger aircraft cargo; require ground/cargo-aircraft-only routing and terminal short-circuit isolation). Require battery_energy_wh disclosure (flag >100Wh for restricted ground logistics). Strictly prohibit loose, uncertified, or damaged lithium cells under Excluded Group 13. [`mandatory_safety_gate`]
- **Exclusion of Digital Telecom Products, Subscriptions & Repair Services** (Mutaz Marketplace Launch Scope — Excluded Groups 11 (Digital Products), 12 (Services & Subscriptions), 13 (Hazardous/Prohibited Goods), and 09 (Adhesives)): Block listings for eSIM data plans, prepaid airtime vouchers, IMEI unlocking services, screen/motherboard repair labor, liquid repair glues/solvents (e.g. B-7000 sold standalone), and RF signal jammers. [`strict_hard_block`]
- **Ethiopia Electrical Plug & Voltage Safety (220V / 50Hz)** (Mutaz Marketplace Consumer Safety Policy (Ethiopia Market)): Require explicit plug_type declaration on all AC wall chargers so buyers know whether a Type C/F Ethiopia-compatible plug is included or an adapter is required. [`mandatory_attribute_check`]

## 2. فجوات الترجمة والمراجعة
- جميع المصطلحات الأمهرية في القسم موسومة `needs_native_review` وتحتاج تدقيق متحدث أصلي بالأمهرية.
- جميع الأنواع والخصائص الجديدة حالتها `PROPOSED` بانتظار اعتماد المالك.


> ملاحظة المرحلة الثالثة: المحتوى السابق محفوظ للمراجعة. انظر `../../phase3_audit/OPEN_REVIEW_AR.md` وملحق المواصفة والقواميس المركزية المصححة. لا يُعد الوصف القديم نتيجة اختبار جديد أو اعتمادًا.
