from datetime import datetime
import dagster as dg
from loguru import logger 
from pathlib import Path
from uuid import uuid4

from utils.B2_ops import B2_Operations
from utils.SN_ops import SN_Operations
from models import FileManifest, File ,FileConfig
from utils.helpers import update_stage, handle_failure,ingestion_completed


b2_ops = B2_Operations()
SN_ops = SN_Operations()

# Ingestion Job assets 

@dg.asset(name="Register_Discoverd_File",
        description="Registering the file metadata to the Manifest",
        group_name="Ingestion",
        io_manager_key="mem_io_manager")
def Register_file(context: dg.AssetExecutionContext,
                  config:FileConfig,)->File:


    filename = config.file_name.split('.')[0]
    stg_filename = f"{filename}_{uuid4().hex}.csv"
    file = File(
        file_id=config.file_id,
        file_name=config.file_name,
        directory=config.directory,
        Upload_date=config.Upload_date,
        Discovered_date=config.Discovered_date,
        stg_filename=stg_filename
    )

    stage = "DISCOVERY"

    row = FileManifest(
        file_id=file.file_id,
        file_name=file.stg_filename,
        directory=file.directory,
        upload_timestamp=file.Upload_date,
        status="DISCOVERED",
        current_stage="DISCOVERY",
        discovered_at=file.Discovered_date,
        dagster_run_id=context.run_id,
    )

    try:
        result = SN_ops.register_file(row)
        update_stage(file,stage)
        return file

    except Exception as e :
        handle_failure(file,stage,e)
        raise
   

@dg.asset(name="Download_file",
        description="Loading the file From B2",
        group_name="Ingestion",
        io_manager_key="mem_io_manager")
def Downading_file(Register_Discoverd_File:File):
    stage = "DOWNLOAD"
    try:    
        Download_file = b2_ops.download_file(Register_Discoverd_File)
        update_stage(Register_Discoverd_File,stage)
        return Download_file

    except Exception as e:
        handle_failure(Register_Discoverd_File,stage,e)
        raise


@dg.asset(name="Loading_to_stage",
        description="Loading data to snowflake stage",
        group_name="Ingestion",
        io_manager_key="mem_io_manager")
def Loading_file_stage(Download_file:File):

    stage = "STAGE_UPLOAD"
    try:
        logger.info(
        "Uploading file_id={}, local_path={}, stg_filename={}",
        Download_file.file_id,
        Download_file.local_path,
        Download_file.stg_filename
    )
        SN_ops.upload_to_stage(Download_file.local_path)
        update_stage(Download_file,stage)
        return Download_file
    
    except Exception as e:
        handle_failure(Download_file,stage,e)
        raise 
        

@dg.asset(name="Copy_to_Raw",
        description="Copying Data from file to Raw tables",
        group_name="Ingestion",
        io_manager_key="mem_io_manager")
def Copy_To_Raw(Loading_to_stage:File):
    stage = "COPY_TO_RAW"
    file = Loading_to_stage

    try:
        result = SN_ops.Copy_to_Raw(Loading_to_stage.stg_filename,Loading_to_stage.directory)
        update_stage(Loading_to_stage,stage)
        return result,file

    except Exception as e:
        handle_failure(Loading_to_stage,stage,e)
        raise



@dg.asset(name="Mark_finished",
          group_name="Ingestion",
          io_manager_key="mem_io_manager")
def Mark_finished(Copy_to_Raw):
    result, file = Copy_to_Raw 
    try:
        ingestion_completed(file,result)
        logger.info('Finished the ingestion Validation')

    except Exception as e:
        logger.exception('Error while Validating the completeness of the Pipeline')
        raise 












    




 










