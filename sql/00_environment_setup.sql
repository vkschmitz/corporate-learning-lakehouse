-- Run in an Azure Databricks SQL warehouse or notebook with catalog-creation privileges.
-- Creates the project namespace. Review workspace policies before running in shared environments.

CREATE CATALOG IF NOT EXISTS dev_learning
COMMENT 'Corporate Learning Lakehouse development catalog';

CREATE SCHEMA IF NOT EXISTS dev_learning.bronze
COMMENT 'Source-aligned raw learning data';

CREATE SCHEMA IF NOT EXISTS dev_learning.silver
COMMENT 'Standardized and validated learning entities';

CREATE SCHEMA IF NOT EXISTS dev_learning.gold
COMMENT 'Business-ready dimensions, facts and analytical marts';

-- Upload the five synthetic CSV files to this governed volume before running notebook 01.
CREATE VOLUME IF NOT EXISTS dev_learning.bronze.landing
COMMENT 'Landing volume for approved Corporate Learning source files';

-- Expected upload location:
-- /Volumes/dev_learning/bronze/landing/raw/users.csv
-- /Volumes/dev_learning/bronze/landing/raw/courses.csv
-- /Volumes/dev_learning/bronze/landing/raw/enrollments.csv
-- /Volumes/dev_learning/bronze/landing/raw/learning_events.csv
-- /Volumes/dev_learning/bronze/landing/raw/feedback.csv

-- Grant privileges to workspace groups through your organization's access model.
-- Do not grant broad access to learner identifiers or free-text feedback by default.
