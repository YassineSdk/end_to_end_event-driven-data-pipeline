
import dagster as dg
from orchestration.assets import * 
from orchestration.jobs import Ingestion_Job
from orchestration.sensor import new_files_sensor





defs = dg.Definitions(
    assets=[
        Register_file,
        Downading_file,
        Loading_file_stage,
        Copy_To_Raw,
        Mark_finished
    ],
    jobs=[Ingestion_Job],
    sensors=[new_files_sensor],
    resources={"mem_io_manager":dg.mem_io_manager}
)