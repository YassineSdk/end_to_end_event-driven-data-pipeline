from sys import exception
from datetime import datetime
import dagster as dg
from loguru import logger 
from pathlib import Path

from utils.B2_ops import B2_Operations
from utils.SN_ops import SN_Operations
from models import FileManifest, File ,FileConfig
from utils.helpers import update_stage, handle_failure


b2_ops = B2_Operations()
SN_ops = SN_Operations()

# Ingestion Job assets 

@dg.asset(name="Register_Discoverd_File",
        description="Registering the file metadata to the Manifest",
        group_name="Ingestion")
def Register_file(config:FileConfig):

    file = File(
        file_id=config.file_id,
        file_name=config.file_name,
        directory=config.directory,
        Upload_date=config.Upload_date,
        Discovered_date=config.Discovered_date
    )

    stage = "DISCOVERY"

    row = FileManifest(
        file_id=file.file_id,
        file_name=file.file_name,
        directory=file.directory,
        upload_timestamp=file.Upload_date,
        status="DISCOVERED",
        current_stage="DISCOVERY"
    )

    try:

        result = SN_ops.register_file(row)
        update_stage(file,stage)
        return file

    except exception as e :
        handle_failure(file,stage,e)
        raise


    

@dg.asset(name="Downloading_file",
        description="Loading the file From B2",
        group_name="Ingestion")
def Downading_file(Register_Discoverd_File:File):
    stage = "DOWNLOAD"
    try:    
        local_path = b2_ops.download_file(Register_Discoverd_File)
        update_stage(Register_Discoverd_File,stage)
        return local_path

    except exception as e:
        handle_failure(Register_Discoverd_File,stage,e)
        raise




@dg.asset(name="Loading_to_stage",
        description="Loading data to snowflake stage",
        group_name="Ingestion")
def Loading_file_stage(Downloading_file:Path,Register_Discoverd_File:File):

    stage = "STAGE_UPLOAD"
    try:
        SN_ops.upload_to_stage(filepath=Downloading_file)
        update_stage(Register_Discoverd_File,stage)

    except exception as e:
        handle_failure(Register_Discoverd_File,stage,e)
        raise 
        



# @dg.asset(name="Copy_to_Raw",
#         description="Copying Data from file to Raw tables",
#         group_name="Ingestion")
# def Copy_To_Raw(file:File):
#     stage = "COPY_TO_RAW"

#     try:
#         SN_ops.Copy_to_Raw(file.file_name,file.directory)
#         update_stage(file,stage)

#     except exception as e:
#         update_stage(file,stage)
#         raise








    




 










