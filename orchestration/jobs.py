import dagster as dg
from orchestration.assets import file_discovery 




ingestion_job = dg.define_asset_job(
    name="ingestion_job",
    selection=[file_discovery]
)