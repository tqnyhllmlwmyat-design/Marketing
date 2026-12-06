# ترتيب الاستيراد الموصى به (Recommended Import Order)

1. `baseline/approved_scope.json` (التثبيت المرجعي للغات والعملات والأقسام).
2. القواميس المرجعية المستقلة في `common/`: `countries.csv`, `measurement_units.csv`, `selling_units.csv`, `conditions.csv`, `colors.csv`, `materials.csv`, `size_systems.csv`, `sizes.csv`, `size_conversions.csv`.
3. الكيانات الهيكلية: `departments.csv` ← `categories.csv` ← `product_types.csv` (`global_taxonomy.json`).
4. الخصائص والقواعد: `attribute_definitions.csv` ← `type_attribute_map.csv` / `resolved_type_attributes.csv` ← `variant_rules.json`, `identifier_rules.json`, `compatibility_rules.json`.
5. الهوية والاكتشاف: `brands.csv`, `manufacturers.csv`, `models.csv`, `naming_rules.csv`, `tags.csv`, `collections.json`, `keywords.csv`, `synonyms.csv`, `translations.csv`.
6. البحث والصلاحيات: `filter_definitions.csv`, `filter_applicability.csv`, `sort_definitions.csv`, `search_engine_mapping.csv`, `roles_permissions.csv`.
7. عينات الاختبار المعزولة: `examples/*.json` (لبيئة التطوير والاختبار فقط — `is_synthetic_example: true`).
