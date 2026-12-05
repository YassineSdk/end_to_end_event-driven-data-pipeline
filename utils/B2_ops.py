from b2sdk.v3 import B2Api,InMemoryAccountInfo
from dotenv import load_dotenv, find_dotenv
import os 
from pydantic import BaseModel
from typing import Literal
from datetime import datetime, timezone
from loguru import logger


load_dotenv(find_dotenv())

class New_files(BaseModel):
    file_id :str
    file_name:str
    directory:Literal[
        'Sales',
        'Campaigns',
        'Customers',
        'Stores',
        'Products',
        'Salespersons'
    ]
    Upload_date:str
    Discovered_date:str




class B2_Operations:
    def __init__(self) -> None:
        pass 

    def get_b2_client(self):
        """
        Connection to the B2 instance
        """
        KEYID = os.getenv("keyID")
        KEY = os.getenv("applicationKey")

        info=InMemoryAccountInfo()
        b2_api = B2Api(info)
        b2_api.authorize_account(KEYID, KEY,"production")

        return b2_api

    def get_bucket(self):
        """
        Get the bucket object
        """
        b2_api = self.get_b2_client()
        bucket_name = os.getenv("B2_BUCKET_NAME")

        return b2_api.get_bucket_by_name(bucket_name)


    def list_files(self)->list[New_files]:
        """Lists the bucket files and medadata
        """

        current_files:list = []
        bucket = self.get_bucket()

        for file_version , folder_name in bucket.ls(recursive=True):
            
            # skipping the file entries and None csv files
            if file_version is None : 
                continue
            if not file_version.file_name.lower().endswith(".csv"):
                continue

            logger.info(file_version.file_name)

            # building one object per file 

            New_file = New_files(
            file_id=file_version.id_,
            file_name=file_version.file_name,
            directory=file_version.file_name.split("/")[0],
            Upload_date=datetime.fromtimestamp(file_version.upload_timestamp / 1000,tz=timezone.utc).isoformat(),
            Discovered_date=datetime.now(timezone.utc).isoformat()
            )
            
            current_files.append(New_file)

        if len(current_files)==0 :
            logger.warning("No files were found in the B2 bucket")
        logger.info("Current  files:{}",current_files)
        return current_files
    
 
B2_ops = B2_Operations()
B2_ops.list_files()

