from pydantic import BaseModel 
from typing import Literal 
from datetime import datetime

class File(BaseModel):
    file_id :str
    file_name:str
    directory:Literal[
        'Sales',
        'Campaigns',
        'Customers',
        'Stores',
        'Products',
        'Salespersons']
    Upload_date:datetime
    Discovered_date:datetime



class FileManifest(BaseModel):
    file_id: str
    file_name: str
    directory: str
    upload_timestamp: datetime
    status: Literal[
        "DISCOVERED",
        "PROCESSING",
        "SUCCESS",
        "QUARANTINED",
        "FAILED"
        "DISCOVERED"]
    current_stage : Literal[
        "DISCOVERY",
        "VALIDATION",
        "STAGE_UPLOAD",
        "COPY_TO_RAW",
        "COMPLETED"]