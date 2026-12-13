-- Apply classification metadata after the Bronze, Silver and Gold tables exist.
-- These are ordinary object tags, not governed tags and not access controls.
-- Requires ownership or APPLY TAG + USE SCHEMA + USE CATALOG privileges.
-- Review the enterprise tag vocabulary before running in a shared environment.

ALTER TABLE dev_learning.bronze.users
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'bronze', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.bronze.courses
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'bronze', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.bronze.enrollments
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'bronze', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.bronze.learning_events
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'bronze', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.bronze.feedback
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'bronze', 'data_product' = 'learning_analytics');

ALTER TABLE dev_learning.silver.users
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'silver', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.silver.courses
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'silver', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.silver.enrollments
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'silver', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.silver.learning_events
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'silver', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.silver.feedback
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'silver', 'data_product' = 'learning_analytics');

ALTER TABLE dev_learning.gold.dim_learner
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'gold', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.gold.dim_course
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'gold', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.gold.fact_enrollment
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'gold', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.gold.fact_learning_event
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'gold', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.gold.fact_feedback
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'gold', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.gold.mart_course_feedback
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'gold', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.gold.mart_course_performance
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'gold', 'data_product' = 'learning_analytics');
ALTER TABLE dev_learning.gold.mart_learning_engagement
  SET TAGS ('business_domain' = 'corporate_learning', 'business_subdomain' = 'learning_operations', 'medallion_layer' = 'gold', 'data_product' = 'learning_analytics');

-- Verify table tags after execution:
SELECT catalog_name, schema_name, table_name, tag_name, tag_value
FROM dev_learning.information_schema.table_tags
WHERE catalog_name = 'dev_learning'
ORDER BY schema_name, table_name, tag_name;
