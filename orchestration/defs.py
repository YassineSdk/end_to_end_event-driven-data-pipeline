
import dagster as dg
from orchestration.assets import file_discovery 
from orchestration.jobs import ingestion_job
from orchestration.sensor import new_files_sensor




defs = dg.Definitions(
    assets=[file_discovery],
    jobs=[ingestion_job],
    sensors=[new_files_sensor]
)