.PHONY: dg_dev temp dbt_debug



dg_dev:
	uv run dagster dev -m orchestration.defs --log-level info

temp:
	rm -rf temp/*

dbt_debug:
	dbt debug --project-dir Sales_analytics_dbt/