from pydantic import BaseModel 
from typing import Literal 
from datetime import datetime
import dagster as dg
from pathlib import Path



class File(BaseModel):
    file_id :str
    file_name:str
    stg_filename:str | None = None
    local_path:Path | None = None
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
    file_name: str |None = None
    directory: str
    upload_timestamp: str
    status: Literal[
                "DISCOVERED",
                "PROCESSING",
                "INGESTED",
                "COMPLETED",
                "QUARANTINED",
                "FAILED"]

    current_stage: Literal[
                "DISCOVERY",
                "DOWNLOAD",
                "VALIDATION",
                "STAGE_UPLOAD",
                "COPY_TO_RAW",
                "TRANSFORMATION",
                "COMPLETED"]
    dagster_run_id: str | None = None
    discovered_at: str | None = None
    ingestion_completed_at: str | None = None
    transformation_completed_at: str | None = None
    error_message: str | None = None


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