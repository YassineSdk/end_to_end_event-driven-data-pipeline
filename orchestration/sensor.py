from click import File
import dagster as dg
from orchestration.jobs import Ingestion_Job
from utils.B2_ops import B2_Operations
from utils.SN_ops import SN_Operations
from loguru import logger 
from models import FileManifest
from uuid import uuid4


b2_ops = B2_Operations()
SN_ops = SN_Operations()

@dg.sensor(
    job=Ingestion_Job,
    name="New_files_discovery",
    minimum_interval_seconds=120,
    default_status=dg.DefaultSensorStatus.RUNNING
    )
def new_files_sensor(context: dg.SensorEvaluationContext):

    # Discover files in B2 
    current_files:list = b2_ops.list_files()

    # Retrieve Registred File IDs
    ingested_files_id:set = SN_ops.get_registered_file_ids()

    # Filtering the Files not existing in the Manifest
    New_files = [
                File for File in current_files
                if File.file_id not in 
                ingested_files_id
                ]

    
    # no new files found
    if not New_files:
        logger.info("No new files found")
        return dg.SkipReason("No new files found.")


    # new files found
    logger.info(f"New files found {[file.file_name for file in New_files]}")
    context.log.info(f"New files found {[file.file_name for file in New_files]}")

    for file in New_files:
        
        logger.info(f"requesting a run for file {file.file_name}.....")
        yield dg.RunRequest(
            run_key=str(uuid4().hex),
            run_config={
                "ops": {
                    "Register_Discoverd_File": {
                        "config":  {
                            "file_id": file.file_id,
                            "file_name": file.file_name,
                            "directory": file.directory,
                            "Discovered_date":file.Discovered_date,
                            "Upload_date": file.Upload_date,
                        }
                    }
                }
            }
        )
        

          
    
