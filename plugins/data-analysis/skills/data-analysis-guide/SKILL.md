---
name: data-analysis-guide
description: >-
  Routes a data request to the right skill in the data-analysis plugin and
  chains them into a workflow. Use when a user asks to write or tune a SQL
  query, check an analysis or its numbers before sharing it, or design,
  index, secure or troubleshoot a Postgres or Supabase database. Points chart
  work to the infographics plugin.
---

# Data Analysis Guide

Start here for data work. This plugin has three skills: one writes SQL across warehouse dialects, one checks an analysis before it is shared, and one holds Postgres and Supabase rules for schema, security and performance. Route the request to the skill that owns the decision, then run the steps in order.

## Pick the skill

| Situation | Skill | Why |
| --- | --- | --- |
| Write, optimise or translate a query for Snowflake, BigQuery, Databricks, Redshift or PostgreSQL, including CTEs, window functions and cohort or funnel queries | sql-queries | It holds the dialect syntax, date and JSON functions, performance tips and query patterns. |
| Check an analysis, its calculations or its conclusions before a stakeholder sees it, or verify that a query's results look right | validate-data | It runs the pre-delivery QA checklist, the pitfall catalogue and the three-level confidence rating. |
| Design a table, pick column types, write migrations, add indexes, write RLS policies, or diagnose a slow query, high CPU, locks or connection limits on Postgres or Supabase | supabase-postgres-best-practices | It loads the ranked rules for query, connection, security, schema, locking, data access and monitoring. |
| Draw a chart, pick a chart type, or choose colours and scales for a figure | infographics plugin | It is outside this plugin. Use its chart-choice and honest-scales skills for the figure, then validate the numbers here. |

If a request names Postgres or Supabase and asks for a query, the query is still sql-queries work, but load supabase-postgres-best-practices first when the query touches schema, indexes or RLS. Use sql-queries for any warehouse that is not Postgres, even when the question sounds like tuning.

## Workflows

**1. Answer a business question with a query (sql-queries, then validate-data)**

- Input: the question, the table names and their grain, the dialect, and the time window.
- Step 1, sql-queries: write the query in the named dialect. Use the CTE layout, filter on the partition or date column, and name the assumptions it makes. Output: the query and a dry run or cost note where the warehouse offers one.
- Step 2, run the query and read the result. Output: the result table, with its row count.
- Step 3, validate-data: check the result before it is shared. Compare row counts before and after each join, confirm subtotals sum to totals, confirm period comparisons cover complete periods of the same length, and rate the analysis on the three-level scale. Output: a Validation Report with its required caveats.
- Do not share the numbers until step 3 rates them Ready to share or Share with caveats, and the caveats are in the write-up.

**2. Check an analysis someone else wrote (validate-data, then sql-queries for fixes)**

- Input: the analysis, its queries and results, and the audience.
- Step 1, validate-data: run the methodology review, the pre-delivery checklist and the pitfall catalogue. Output: the Validation Report.
- Step 2, sql-queries: rewrite any query the report marks as wrong, such as a join that multiplies rows or a period comparison with a partial month. Output: the corrected query.
- Step 3, validate-data: re-check the corrected numbers against the same checklist. Output: a final rating.

**3. Design or fix a Postgres or Supabase database (supabase-postgres-best-practices, then sql-queries)**

- Input: the schema or the slow query, its EXPLAIN output, the row counts, and any tenant or access rule.
- Step 1, supabase-postgres-best-practices: find the rule that applies. For a slow query, start with the query and monitoring rules, index the filter and join columns, and confirm with EXPLAIN ANALYZE. For tenant data, enable row-level security and wrap auth calls in a select. Output: the schema change or the index, and the rule each one follows.
- Step 2, sql-queries: write the queries that use the new schema, in the Postgres dialect. Output: the queries.
- Step 3, validate-data: check that the numbers the queries return match the source before anyone relies on them. Output: a rating.

**4. Put a result into a chart (infographics, then validate-data)**

- Step 1, validate-data: confirm the numbers are ready to share.
- Step 2, infographics: choose the chart type and the scale. A bar chart starts at zero, as validate-data's visualisation review requires.
- Step 3, validate-data: check that the chart title states what the chart shows and the date range it covers.

## Pro habits

1. Name the grain of every table before you join it, and say what one row means (sql-queries, Common SQL Patterns).
2. Filter on the partition or date column before you aggregate, to cut the bytes scanned (sql-queries, BigQuery performance tips).
3. Count entities with COUNT(DISTINCT) after a join, and check row counts before and after each join (validate-data, Join Explosion).
4. Compare only complete periods of the same length, or note the partial one (validate-data, Incomplete Period Comparison).
5. Keep one definition of each metric across periods, and write any change in the caveats (validate-data, Denominator Shifting).
6. Index the columns a query filters and joins on, and index foreign keys (supabase-postgres-best-practices, query-missing-indexes and schema-foreign-key-indexes).
7. Enable row-level security on every table that holds tenant data, and test it as two users (supabase-postgres-best-practices, security-rls-basics).
8. Use cursor pagination for long lists instead of OFFSET (supabase-postgres-best-practices, data-pagination).

## Amateur tells

1. A bar chart whose y-axis starts above zero. Fix: start the axis at zero, or switch to a chart that does not need a zero baseline (validate-data, Visualization Review; infographics honest-scales).
2. An average of averages across groups of different sizes. Fix: aggregate from the raw rows and take a weighted average (validate-data, Average of Averages).
3. A "this week is down" claim on a Wednesday. Fix: compare complete periods, or the same number of days (validate-data, Incomplete Period Comparison).
4. SELECT * in a warehouse query that bills per byte scanned. Fix: list the columns you need (sql-queries, BigQuery performance tips).
5. A Postgres policy that calls auth.uid() for every row. Fix: wrap it as (select auth.uid()) (supabase-postgres-best-practices, security-rls-performance).
6. Mixed-case quoted identifiers such as "Users". Fix: use lowercase snake_case names (supabase-postgres-best-practices, schema-lowercase-identifiers).
7. Numbers shared with no as-of date or definitions. Fix: state the as-of date, the time zone and each metric's definition (validate-data, Documentation Standards).

## Before you hand off

- The query runs in the named dialect, and its assumptions are written in the reply.
- Every join has a row count check, and every total has a subtotal check.
- The analysis has a rating from validate-data, and its required caveats appear in the write-up.
- Any schema or policy change has been checked with EXPLAIN ANALYZE or with a test as two different users.
- Charts come from the infographics plugin and start their axes at zero for bars.

## When not to use this plugin

- Building a dashboard or a visual design. Use the infographics or ui-design plugins.
- A data pipeline, ETL job or dbt model that is not a query. None of the three skills covers it.
- Non-SQL analysis such as a regression in Python or R. Use statistical analysis outside this plugin.
- Frontend work on a page that reads the data. Use the ui-design plugin for the interface.
