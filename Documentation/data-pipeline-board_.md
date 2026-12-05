---

kanban-plugin: board

---

## Milestone 1 : Infrastructure

- [x] setting up snowflake : account , Warehouse , role , Database , Schemas, Stage
- [x] setting up BlackBlaze account , bucket , folders
- [ ] Design and create the processed-files tracking table.
- [x] Project configuration, resources and Snowflake/B2 connections.
- [ ] Initialize dbt project and configure Snowflake connection.


## Milestone 2: Ingestion Job

- [ ] implimenting B2 Operations connect, Load_to_stage, Copy_to_Raw
- [ ] implimenting B2 Operations connect, list , download
- [ ] implimenting File discovery with Dagster sensors
- [ ] Implement Dagster sensor to discover new files in B2.
- [ ] Create independent ingestion runs for each eligible file or logical data unit.
- [ ] Validate CSV structure, expected columns and file integrity.
- [ ] Handle processed, quarantined and failed files.
- [ ] Implement retries, idempotency, logging and failure isolation.


## Milestone 3 : dbt Transformations
Define RAW sources and implement staging models.
- [ ] Intermediate Transformations :	Implement business logic, joins and intermediate models.
- [ ] Dimensional Modeling :	Design and implement fact and dimension tables.
- [ ] Analytics Marts :	Build sales, product, store and customer analytics models.
- [ ] Incremental Processing :	Implement incremental strategies and historical data handling.
- [ ] Selective dbt Execution	: Trigger only the affected downstream models following ingestion.
- [ ] Data Quality & Testing :	Implement dbt tests, business validation and data integrity checks.
- [ ] Documentation & Final Validation :	Generate dbt documentation and validate the end-to-end pipeline.


**Complete**



%% kanban:settings
```
{"kanban-plugin":"board","lane-width":408,"show-checkboxes":true}
```
%%
