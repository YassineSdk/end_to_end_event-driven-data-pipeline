from loguru import logger 
from models import *
from utils.SN_ops import SN_Operations




SN_ops = SN_Operations()

def handle_failure(file:File, stage: str, error:Exception):

    logger.exception(
        f"File {file.file_id} failed at stage {stage}: {error}"
    )

    SN_ops.update_file_status(
        status="FAILED",
        current_stage=stage,
        file_id=file.file_id,
        error_message=str(error)
    )



def update_stage(file:File, stage: str):

    logger.success(
        f"File {file.file_id} successed at stage {stage}"
    )
    SN_ops.update_file_status(
        status="PROCESSING",
        current_stage=stage,
        file_id=file.file_id
    )

def ingestion_completed(file:File,result:list[tuple]):
    """
    Checks the results of the Pipeline and Confirms the the Sucess of the Ingection Pipeline
    """
    rows_parsed = sum(int(r[2]) for r in result if len(r) >= 4)
    rows_loaded = sum(int(r[3]) for r in result if len(r) >= 4)
    status = result[0][1] if result else "NO_FILES"

    if (rows_parsed == rows_loaded) and (str(status).lower() == "loaded"):
        SN_ops.update_file_status(
            status="COMPLETED",
            current_stage="COMPLETED",
            file_id=file.file_id
        )
    else:
        SN_ops.update_file_status(
            status="FAILED",
            current_stage="COMPLETED",
            file_id=file.file_id
        )





