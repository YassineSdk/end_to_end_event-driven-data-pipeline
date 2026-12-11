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