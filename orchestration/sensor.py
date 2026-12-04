import dagster as dg
from orchestration.jobs import ingestion_job
from utils.ingestion import list_files
import uuid



ingested_files={'CV_Yassine_Sadiki_Data_Scientist_ins.pdf',
                'Yassine_Sadiki_CV_Data_Engineer.pdf',
                'model.ipynb'}

@dg.sensor(
    job=ingestion_job,
    name="New_files_discovery",
    minimum_interval_seconds=120,
    default_status=dg.DefaultSensorStatus.RUNNING
    )
def new_files_sensor(context: dg.SensorEvaluationContext):

    # getting the new filenames 
    current_files = set(list_files())
    new_files = current_files -ingested_files 

    # no new files found
    if not new_files:
        return dg.SkipReason("No new files found.")

    # new files found
    context.log.info(f"New files found {new_files}")

    files = sorted(new_files)

    return dg.RunRequest(
        run_key=str(uuid.uuid4())[:5],
        run_config={
            "ops":{
                "file_discovery":{
                    "config":{
                        "files":files
                    }
                }
            }
        }
    )

    
