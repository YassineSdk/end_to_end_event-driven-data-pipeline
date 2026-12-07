.PHONY: dg_dev activate



dg_dev:
	uv run dagster dev -m orchestration.defs --log-level info --code-server-log-level info

