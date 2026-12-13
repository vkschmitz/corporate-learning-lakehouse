# SQL Analytics and Serving

## Purpose

Define the analytical questions and SQL patterns that will serve learning analytics consumers. Queries should use the documented entity grain and metric definitions.

## Example: enrollments and completion by course

```sql
SELECT
    c.course_id,
    c.course_name,
    COUNT(DISTINCT e.enrollment_id) AS enrollment_count,
    COUNT(DISTINCT CASE
        WHEN LOWER(e.status) = 'completed' THEN e.enrollment_id
    END) AS completed_enrollment_count,
    ROUND(
        COUNT(DISTINCT CASE
            WHEN LOWER(e.status) = 'completed' THEN e.enrollment_id
        END) * 100.0
        / NULLIF(COUNT(DISTINCT e.enrollment_id), 0),
        2
    ) AS completion_rate_pct
FROM silver_enrollments e
JOIN silver_courses c
    ON e.course_id = c.course_id
GROUP BY c.course_id, c.course_name
ORDER BY enrollment_count DESC;
```

## Example: participation by department

```sql
SELECT
    u.department,
    COUNT(DISTINCT e.user_id) AS enrolled_learners,
    COUNT(DISTINCT e.enrollment_id) AS enrollments
FROM silver_enrollments e
JOIN silver_users u
    ON e.user_id = u.user_id
GROUP BY u.department
ORDER BY enrolled_learners DESC;
```

## Example: feedback by course

```sql
SELECT
    c.course_id,
    c.course_name,
    COUNT(f.feedback_id) AS feedback_count,
    ROUND(AVG(f.rating), 2) AS average_rating
FROM silver_feedback f
JOIN silver_courses c
    ON f.course_id = c.course_id
GROUP BY c.course_id, c.course_name
ORDER BY average_rating DESC;
```

## Query standards

- Use explicit column lists.
- Declare the grain and avoid fact-to-fact fan-out.
- Use NULLIF to protect rate calculations.
- Keep business logic in governed models where possible.
- Validate query results against source records and metric definitions.
- Do not publish learner-level details without an approved use case and access policy.

## Execution note

The examples are templates. Table names assume the proposed Silver model and will need catalog/schema qualification in the Databricks environment. No executable SQL files are currently committed under `sql/`.
