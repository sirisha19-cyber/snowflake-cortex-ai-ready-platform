# snowflake-cortex-ai-ready-platform
Build AI-ready dimensional model in Snowflake + dbt-style transformations + data quality checks + Cortex AI usage placeholders.
# Snowflake Cortex AI-Ready Data Platform (B2B)

## Overview
This project demonstrates how to build an AI-ready analytics foundation in Snowflake using:
- Dimensional modeling (facts + dimensions)
- Incremental ELT patterns (dbt-style)
- Data quality checks
- Cortex AI usage patterns for embeddings/summarization/classification (placeholders)

Use case: B2B SaaS company combining CRM + billing + product usage + support tickets.

## Architecture
1) Raw landing tables (JSON/CSV)
2) Staging models (clean & standardized)
3) Core dims/facts (star schema)
4) AI features layer (text embeddings & summaries)
5) Quality + observability checks

## How to Run (Local / Mock)
This repo includes sample data and generates SQL to run in Snowflake.
- Use `samples/` data to understand schema
- Use `sql/` for DDL + transformations
- Use `scripts/` for generating incremental loads + checks

## Production Notes
- Use environment variables for Snowflake credentials
- Do not commit secrets
- Add tasks/streams for incremental pipelines as needed

## Tech
Snowflake, SQL, dbt-style modeling, Python, data quality checks, Cortex AI patterns
