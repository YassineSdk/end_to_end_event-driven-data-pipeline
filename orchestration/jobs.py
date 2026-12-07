import dagster as dg
from orchestration.assets import * 




Ingestion_Job = dg.define_asset_job(
    name="Ingestion_Job",
    selection=dg.AssetSelection.groups("Ingestion")
)
