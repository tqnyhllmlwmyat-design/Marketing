# CAT-02 | الحواسيب وتقنية المعلومات (Computers & IT) — المواصفة الهندسية التخصصية (المرحلة الثانية)

## 1. الهوية والنطاق المعتمد
- **معرّف القسم:** `CAT-02` | **الحالة:** معتمد للإطلاق (`APPROVED_BASELINE`)؛ الأنواع والخصائص التفصيلية مسودة مقترحة (`PROPOSED`).
- **الفلاتر المتخصصة المعتمدة حصريًا (DOC-0008):** المعالج، RAM، التخزين، كرت الشاشة.
- **الإحصاءات المشتقة من مصدر الحقيقة (`common/`):** 8 فئة L2، 6 فئة L3 اختيارية، 20 نوع منتج (`PT`)، 8 خاصية فريدة، 146 ربط خاصية محلول، 8 وسمًا، 4 مجموعة، 14 كلمة مفتاحية، 7 مرادفًا سياقيًا.
- **قواعد القبول والاستبعاد:** منتجات مادية قابلة للبيع والتخزين والشحن، غير غذائية وغير دوائية، دون تاريخ انتهاء صلاحية أو تبريد، مع استبعاد المجموعات الـ13 على مستوى نوع المنتج وخصائصه الفعلية.

## 2. الشجرة التصنيفية (L2 وL3 الاختياري — دون L4)
- `CAT-02-C0001` (L2 ← `CAT-02`): **الحواسيب المحمولة ومحطات العمل المتنقلة** / Laptops & Mobile Workstations — Portable personal computers with integrated display, keyboard, and battery, including consumer, business, ultrabook, 2-in-1 convertible, Chromebook, gaming, and mobile workstation laptops.
- `CAT-02-S0001` (L3 ← `CAT-02-C0001`): **حواسيب الألعاب ومحطات العمل المتنقلة** / Gaming & Mobile Workstation Laptops — Optional L3 subcategory for high-TDP laptops featuring discrete GPUs (GeForce RTX/Radeon/RTX PRO), high-refresh displays, and workstation ISV-class performance.
- `CAT-02-S0002` (L3 ← `CAT-02-C0001`): **حواسيب الأعمال والاستخدام اليومي** / Business, Everyday & Ultrabook Laptops — Optional L3 subcategory for mainstream, student, enterprise business, ultrabook, 2-in-1 convertible, and Chromebook laptops.
- `CAT-02-C0002` (L2 ← `CAT-02`): **الحواسيب المكتبية والكل في واحد والخوادم** / Desktops, All-in-One & Servers — Stationary computing systems including tower/SFF desktops, All-in-One PCs, Mini PCs, Thin Clients, fixed workstations, and rack/tower servers.
- `CAT-02-S0003` (L3 ← `CAT-02-C0002`): **حواسيب الكل في واحد والميني بي سي** / All-in-One, Mini PCs & Thin Clients — Optional L3 subcategory for compact desktop form factors where display and compute are integrated (All-in-One) or miniaturized (Mini PC / Thin Client).
- `CAT-02-S0004` (L3 ← `CAT-02-C0002`): **محطات العمل المكتبية والخوادم** / Fixed Workstations & Servers — Optional L3 subcategory for enterprise-grade fixed workstations and physical tower/rackmount servers.
- `CAT-02-C0003` (L2 ← `CAT-02`): **شاشات الحاسوب** / Computer Monitors — Dedicated computer display hardware including office, gaming, curved, ultrawide, color-accurate creator, touchscreen, and USB-C portable monitors.
- `CAT-02-C0004` (L2 ← `CAT-02`): **مكونات الحاسوب الداخلية** / Internal PC Components — Physical internal hardware components used to build or upgrade desktops, workstations, laptops, and servers.
- `CAT-02-S0005` (L3 ← `CAT-02-C0004`): **المعالجات واللوحات الأم وكروت الشاشة** / CPUs, Motherboards & Graphics Cards — Optional L3 subcategory for core silicon and platform components with strict socket/chipset/PCIe compatibility dependencies.
- `CAT-02-S0006` (L3 ← `CAT-02-C0004`): **الذاكرة ومزودات الطاقة والصناديق والتبريد** / Memory (RAM), PSUs, Cases & Air Cooling — Optional L3 subcategory for system memory modules, ATX/SFX power supplies, PC chassis, and mechanical air coolers/fans.
- `CAT-02-C0005` (L2 ← `CAT-02`): **أجهزة ووحدات التخزين** / Storage Devices & Drives — Physical internal and external data storage hardware including M.2 NVMe/SATA SSDs, 2.5/3.5-inch HDDs, portable drives, USB flash drives, and NAS enclosures.
- `CAT-02-C0006` (L2 ← `CAT-02`): **معدات الشبكات والاتصال** / Networking & Connectivity Hardware — Physical wired and wireless networking equipment including Wi-Fi routers, mesh systems, 4G/5G LTE modems, managed/unmanaged switches, access points, NICs, patch panels, and Ethernet cables. Wireless/telecom devices require ECA Type Approval verification.
- `CAT-02-C0007` (L2 ← `CAT-02`): **الطابعات والماسحات الضوئية** / Printers, Scanners & Copiers — Physical printing, scanning, and multifunction imaging hardware only (laser, inkjet/tank, multifunction, thermal receipt/label printers, flatbed/sheet-fed scanners). Ink bottles and toner cartridges are flagged as conditional/excluded review items.
- `CAT-02-C0008` (L2 ← `CAT-02`): **الملحقات الطرفية ومحطات الإرساء ومستلزمات الطاقة** / Computer Peripherals, Docks & Power Accessories — Physical computer input devices, docking stations, hubs, laptop AC power adapters, display cables, and UPS/surge protection hardware for IT systems.

## 3. أنواع المنتجات الداخلية (`PT`) وتعريفاتها ومبررات الفصل
- `PT-02-000001` (**حاسوب محمول قياسي أو للأعمال** / Standard & Business Laptop — `CAT-02-S0002`): Portable laptop designed for office, education, business, or everyday use, including ultrabooks, 2-in-1 convertibles, and Chromebooks. | *مبرر الفصل:* Distinct thermal, power, and integrated-GPU profile compared to high-TDP Gaming/Workstation laptops.
- `PT-02-000002` (**حاسوب محمول للألعاب أو محطة عمل متنقلة** / Gaming & Mobile Workstation Laptop — `CAT-02-S0001`): High-performance laptop equipped with a discrete GPU, high-wattage AC adapter, and high-refresh or color-calibrated display. | *مبرر الفصل:* Requires mandatory discrete GPU model, VRAM, display refresh rate, and higher-wattage charger attributes.
- `PT-02-000003` (**حاسوب مكتبي برجي أو مدمج** / Desktop Tower / SFF PC — `CAT-02-C0002`): Stationary desktop computer in tower, mini-tower, or Small Form Factor (SFF) chassis without integrated display. | *مبرر الفصل:* No built-in screen or battery; differs from All-in-One and Mini PCs in chassis form factor and PCIe/RAM expandability.
- `PT-02-000004` (**حاسوب مكتبي الكل في واحد** / All-in-One Desktop PC — `CAT-02-S0003`): Desktop computer integrating the motherboard, processor, storage, and display into a single enclosure. | *مبرر الفصل:* Requires display size/resolution attributes alongside desktop CPU/RAM/storage specs.
- `PT-02-000005` (**حاسوب مصغر أو عميل رفيع** / Mini PC & Thin Client — `CAT-02-S0003`): Ultra-compact desktop computer (Mini PC / NUC / Micro Tower) or enterprise Thin/Zero Client. | *مبرر الفصل:* Explicitly listed in Google Taxonomy (8539) and Jiji Ethiopia (Micro Tower PC / Thin Client) with distinct power/mounting specs.
- `PT-02-000006` (**خادم مادي أو محطة عمل مكتبية** / Physical Server & Fixed Workstation — `CAT-02-S0004`): Enterprise rackmount/tower server or ISV-certified fixed desktop workstation supporting ECC memory and multi-drive arrays. | *مبرر الفصل:* Distinct rack-unit (U) / workstation chassis, ECC RAM, and redundant PSU attributes.
- `PT-02-000007` (**شاشة حاسوب** / Computer Monitor — `CAT-02-C0003`): Standalone computer display monitor (flat, curved, ultrawide, gaming, or portable USB-C). | *مبرر الفصل:* Requires panel type, refresh rate, resolution, response time, VESA mount, and video ports (HDMI/DP/USB-C); no CPU/RAM/Storage.
- `PT-02-000008` (**معالج حاسوب (CPU)** / Desktop / Server Processor (CPU) — `CAT-02-S0005`): Retail boxed or tray central processing unit for desktop, workstation, or server motherboards. | *مبرر الفصل:* Requires CPU socket, core/thread count, TDP, and supported memory generation for strict motherboard compatibility.
- `PT-02-000009` (**كرت شاشة منفصل (GPU)** / Discrete Graphics Card (GPU) — `CAT-02-S0005`): Add-in PCIe graphics card for gaming, rendering, AI workloads, or multi-monitor output. | *مبرر الفصل:* Requires VRAM capacity/type, PCIe generation, card length, and recommended PSU wattage.
- `PT-02-000010` (**لوحة أم (Motherboard)** / Motherboard — `CAT-02-S0005`): Main system circuit board connecting CPU, RAM, storage, expansion cards, and I/O interfaces. | *مبرر الفصل:* Central compatibility anchor defining CPU socket, chipset, RAM generation/slots, M.2 slots, and ATX/mATX/ITX form factor.
- `PT-02-000011` (**وحدة ذاكرة عشوائية (RAM)** / RAM Memory Module / Kit — `CAT-02-S0006`): System memory stick or multi-stick kit (DDR4/DDR5, DIMM for desktop or SO-DIMM for laptop/Mini PC). | *مبرر الفصل:* Requires memory generation, form factor (DIMM vs SO-DIMM), speed (MT/s), and kit capacity for compatibility.
- `PT-02-000012` (**مزود طاقة للحاسوب (PSU)** / PC Power Supply Unit (PSU) — `CAT-02-S0006`): Internal ATX/SFX switching power supply unit converting AC mains to regulated DC rails for PC components. | *مبرر الفصل:* Requires continuous wattage rating, efficiency tier, modularity, and AC input voltage range (220-240V 50Hz for Ethiopia).
- `PT-02-000013` (**صندوق حاسوب أو مبرد هوائي** / PC Case & Air Cooler / Fan — `CAT-02-S0006`): Physical desktop computer chassis (Mid/Full Tower, SFF) and mechanical heatsink/fan air cooling hardware. | *مبرر الفصل:* Requires motherboard form factor support, max GPU length, and CPU socket bracket compatibility; excludes chemical pastes.
- `PT-02-000014` (**قرص تخزين داخلي (SSD / HDD)** / Internal SSD & Hard Drive (HDD) — `CAT-02-C0005`): Internal solid-state drives (M.2 NVMe PCIe, M.2 SATA, 2.5-inch SATA) and mechanical hard disk drives (2.5/3.5-inch SATA/SAS). | *مبرر الفصل:* Requires interface protocol (NVMe PCIe Gen vs SATA), physical form factor (M.2 2280/2242 vs 2.5/3.5 in), and capacity.
- `PT-02-000015` (**وحدة تخزين خارجية أو ذاكرة فلاش** / External SSD, HDD & USB Flash Drive — `CAT-02-C0005`): Portable external SSDs, external hard drives (e.g., WD My Passport), USB flash drives, and diskless NAS enclosures. | *مبرر الفصل:* Uses external host interfaces (USB-A/USB-C/Thunderbolt) rather than internal M.2/SATA slots.
- `PT-02-000016` (**راوتر واي فاي أو مودم LTE/5G أو نظام ميش** / Wi-Fi Router, Mesh System & LTE/5G Modem — `CAT-02-C0006`): Wireless routing and cellular broadband CPE hardware (Wi-Fi 5/6/6E/7 routers, mesh nodes, 4G/5G LTE routers, portable MiFi). Subject to ECA Type Approval. | *مبرر الفصل:* Requires Wi-Fi standard, cellular band (if LTE/5G), WAN/LAN port speed, and mandatory ECA Type Approval compliance tracking.
- `PT-02-000017` (**محول شبكة (Switch) أو نقطة وصول لاسلكية (AP)** / Network Switch, Access Point & Wired/Wireless Adapter — `CAT-02-C0006`): Enterprise/SMB managed or unmanaged Ethernet switches (including PoE), wireless access points, repeaters, USB/PCIe Wi-Fi adapters, patch panels, and Ethernet cables. | *مبرر الفصل:* Requires port count, PoE budget, management tier (managed/unmanaged), and ECA Type Approval flag for RF-transmitting APs/adapters.
- `PT-02-000018` (**طابعة (ليزر / نافثة للحبر / حرارية / متعددة الوظائف)** / Printer & Multifunction Printer (Hardware Only) — `CAT-02-C0007`): Physical laser, ink-tank, inkjet, multifunction (print/copy/scan), thermal POS receipt, and label printer hardware. | *مبرر الفصل:* Requires print technology, color capability, duplex, connectivity (USB/Ethernet/Wi-Fi), and strict exclusion of standalone chemical ink/toner refills.
- `PT-02-000019` (**ماسح ضوئي للمستندات (Scanner)** / Document & Flatbed Scanner — `CAT-02-C0007`): Dedicated flatbed, sheet-fed ADF, or portable physical document scanner. | *مبرر الفصل:* Distinct optical DPI, ADF sheet capacity, and duplex scanning attributes without print engine specs.
- `PT-02-000020` (**لوحة مفاتيح أو فأرة أو محطة إرساء أو شاحن لابتوب** / Keyboard, Mouse, Docking Station & Laptop Charger — `CAT-02-C0008`): Physical computer input peripherals, USB-C/Thunderbolt docking stations, laptop AC power adapters, and IT display/data cables. | *مبرر الفصل:* Requires interface/connector type, keyboard layout (EN/AR/AM), and power delivery wattage/voltage for chargers & docks.

## 4. قواعد المتغيرات والموديلات والعروض (`04_VARIANTS.json`)
- تُمثل المتغيرات خيارات الشراء الفعلية فقط دون توليد حاصل ضرب ديكارتي أعمى، ويرتبط عرض التاجر بـ `variant_id` محدد.
```json
{
  "principles": [
    "Only real, buyable configuration options within the same master model/chassis generation become variant axes.",
    "Never auto-generate Cartesian products of all RAM x Storage x Color options; only valid OEM/merchant-verified SKUs are instantiated.",
    "Faceted search MUST evaluate variant-level attributes within the exact same variant (e.g., 16GB/512GB + 32GB/1TB must NOT match a filter for 16GB + 1TB).",
    "Offer-level attributes (price, currency ETB/USD, stock, condition New/Used, merchant city) live on merchant offers, NEVER on master variants."
  ],
  "allowed_variant_axes_by_family": [
    {
      "family": "Laptops & Desktops (PT-02-000001..000005)",
      "axes": [
        "ATTR-02-001 (CPU tier within same model chassis)",
        "ATTR-02-002 (RAM Capacity)",
        "ATTR-02-003 (Storage Capacity)",
        "ATTR-02-004 (GPU tier within same chassis)",
        "ATTR-02-012 (Display Resolution)",
        "ATTR-02-020 (Keyboard Layout)",
        "ATTR-02-027 (Color)"
      ]
    },
    {
      "family": "Storage & RAM Components (PT-02-000011, 000014, 000015)",
      "axes": [
        "ATTR-02-002 (RAM Capacity)",
        "ATTR-02-003 (Storage Capacity)",
        "ATTR-02-027 (Color for external drives)"
      ]
    },
    {
      "family": "Networking Switches & Cables (PT-02-000017)",
      "axes": [
        "ATTR-02-022 (Ethernet Port Count)",
        "cable_length_m"
      ]
    },
    {
      "family": "Monitors & Peripherals (PT-02-000007, 000020)",
      "axes": [
        "ATTR-02-027 (Color)",
        "ATTR-02-020 (Keyboard Layout)"
      ]
    }
  ],
  "separate_master_product_triggers": [
    "Different laptop chassis generation (e.g., ThinkPad X1 Carbon Gen 12 vs Gen 13) or different screen size (14-inch vs 16-inch).",
 
```

## 5. قواعد التوافق والضوابط التنظيمية والسلامة
### التوافق
- `CPU_TO_MOTHERBOARD`: PT-02-000008 → PT-02-000010 (حقول المطابقة: ['ATTR-02-007 (CPU Socket)', 'ATTR-02-008 (Chipset)', 'cpu_tdp_w <= motherboard_max_cpu_tdp_w']; المجهول: لا يعرض كمتوافق)
- `RAM_TO_BOARD_OR_LAPTOP`: PT-02-000011 → ['PT-02-000010', 'PT-02-000001', 'PT-02-000002'] (حقول المطابقة: ['ATTR-02-006 (DDR4 vs DDR5; DIMM vs SO-DIMM)', 'free_ram_slots > 0', 'module_capacity <= max_supported_ram_gb']; المجهول: لا يعرض كمتوافق)
- `STORAGE_M2_TO_BOARD_OR_LAPTOP`: PT-02-000014 → ['PT-02-000010', 'PT-02-000001', 'PT-02-000002'] (حقول المطابقة: ['ATTR-02-016 (M.2 NVMe PCIe vs M.2 SATA; length 2242/2260/2280; single-sided vs double-sided)']; المجهول: لا يعرض كمتوافق)
- `CHARGER_TO_LAPTOP`: PT-02-000020 → ['PT-02-000001', 'PT-02-000002'] (حقول المطابقة: ['ATTR-02-019 (Connector Type: USB-C PD vs Barrel diameter)', 'ATTR-02-018 (Wattage >= laptop_required_w)', 'output_voltage_v == laptop_input_voltage_v']; المجهول: لا يعرض كمتوافق)
- `GPU_TO_CASE_AND_PSU`: PT-02-000009 → ['PT-02-000012', 'PT-02-000013', 'PT-02-000010'] (حقول المطابقة: ['pcie_x16_slot_present', 'gpu_length_mm <= case_max_gpu_length_mm', 'psu_wattage_w >= gpu_recommended_psu_w']; المجهول: لا يعرض كمتوافق)
- `MONITOR_TO_HOST_VIDEO`: PT-02-000007 → ['PT-02-000001', 'PT-02-000002', 'PT-02-000003', 'PT-02-000009'] (حقول المطابقة: ['ATTR-02-026 (HDMI 2.0/2.1, DisplayPort 1.4, USB-C DP Alt Mode)']; المجهول: لا يعرض كمتوافق)

### التنظيم والسلامة (إثيوبيا والحدود اللوجستية)
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`NEEDS_VERIFICATION`]
- **** ():  [`CONDITIONAL_EXCLUDED_REVIEW`]
- **** ():  [`CONDITIONAL_LOGISTICS_SAFETY`]
- **** ():  [`CONDITIONAL_TECH_CHECK`]

## 6. الربط بالملفات المرجعية
- الأنواع: `02_PRODUCT_TYPES.csv` | الخصائص المحلولة: `03_ATTRIBUTE_MATRIX.csv` | المتغيرات: `04_VARIANTS.json` | الاختبارات: `11_EDGE_CASES_AND_TESTS.csv` | المصادر: `12_SOURCE_AND_TRACEABILITY.csv`.


## ملحق تصحيح المرحلة الثالثة — CAT-02
المصدر الحاكم للمصفوفة هو `common/attribute_definitions.csv` و`common/type_attribute_map.csv` والنسخة المحلولة `03_ATTRIBUTE_MATRIX.csv` (258 علاقة). استعيدت الخصائص من مخرجات البحث الخام؛ الشرط `scope_review=true` يمنع تفسير النطاق المرشح باعتباره إلزاميًا أو معتمدًا. فلاتر الإطلاق من القاموس المصحح، والوسوم والمجموعات قيد مراجعة قواعد التعيين، والمرادفات التاريخية محجوزة لحين تدقيق التكافؤ. لا اعتماد تلقائي للشجرة أو الحدود أو المنتجات. `phase3_audit/product_scope_review.csv` يسجل نقاط الالتباس مع الأقسام المؤجلة.
