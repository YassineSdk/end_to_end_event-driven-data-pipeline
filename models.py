from pydantic import BaseModel 
from typing import Literal 
from datetime import datetime
import dagster as dg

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
    Upload_date:str
    Discovered_date:str



class FileManifest(BaseModel):
    file_id: str
    file_name: str
    directory: str
    upload_timestamp: str
    status: Literal[
        "DISCOVERED",
        "PROCESSING",
        "SUCCESS",
        "QUARANTINED",
        "FAILED"]
    current_stage : Literal[
        "DISCOVERY",
        "DOWNLOAD",
        "VALIDATION",
        "STAGE_UPLOAD",
        "COPY_TO_RAW",
        "COMPLETED"]


class FileConfig(dg.Config):
        file_id :str
        file_name:str
        directory:Literal[
        'Sales',
        'Campaigns',
        'Customers',
        'Stores',
        'Products',
        'Salespersons']
        Upload_date:str
        Discovered_date:str