.PHONY: dg_dev activate



dg_dev:
	uv run dagster dev -m orchestration.defs

