import dagster as dg

from utils.B2_ops import B2_Operations
from utils.SN_ops import SN_Operations
from models import *

from loguru import logger 

b2_ops = B2_Operations()
SN_ops = SN_Operations()

# Ingestion Job assets 

@dg.asset
def Downading_file(file:File):
    
    file_id = file.file_id
    local_path = f"temp/{file.file_name}_{file_id[:4]}.csv"

    b2_ops.download_file(file_id,local_path)

    return local_path


@dg.asset
def Loading_file_stage(local_path):
    SN_ops.upload_to_stage(filepath=local_path)


    




 










