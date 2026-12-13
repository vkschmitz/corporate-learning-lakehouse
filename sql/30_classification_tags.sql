-- GOVERNANCE GUARDRAIL
-- This file is intentionally non-mutating.
-- The current catalog is dev_learning and no DEV/PRD boundary is implemented.
-- Per the project policy, do NOT assign official business Domain/Subdomain tags
-- to Bronze, Silver or development Gold assets.
-- Do not apply certification from this script.
--
-- After an approved production catalog exists, a business owner/steward has
-- approved the assets, and the enterprise tag vocabulary is approved, adapt
-- the commented template below to the exact production catalog and scope.

-- 1. Read-only inventory: inspect the current tags.
SELECT
  catalog_name,
  schema_name,
  table_name,
  tag_name,
  tag_value
FROM dev_learning.information_schema.table_tags
WHERE catalog_name = 'dev_learning'
ORDER BY schema_name, table_name, tag_name;

-- 2. Read-only inventory: inspect candidate business tables.
SELECT
  table_catalog,
  table_schema,
  table_name,
  table_type
FROM dev_learning.information_schema.tables
WHERE table_schema = 'gold'
ORDER BY table_name;

-- 3. Example ONLY for a future approved production asset.
-- Replace <prd_catalog> with the actual production catalog after approval.
-- Do not execute against dev_learning.
--
-- ALTER TABLE <prd_catalog>.gold.fact_enrollment
--   SET TAGS (
--     'business_domain' = 'corporate_learning',
--     'business_subdomain' = 'learning_operations'
--   );
--
-- Layer classification may be managed separately from business taxonomy.
-- A medallion_layer tag can be considered for technical discovery only after
-- the enterprise vocabulary and tag ownership are approved.
--
-- Certification is a separate native lifecycle signal. Use the dedicated
-- certification policy and named approval process, not custom tags here.
