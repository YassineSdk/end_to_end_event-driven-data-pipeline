.PHONY: dg_dev temp



dg_dev:
	uv run dagster dev -m orchestration.defs --log-level info

temp:
	rm -rf temp/*
