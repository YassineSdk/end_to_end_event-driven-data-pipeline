
from utils import SN_ops
from utils.B2_ops import B2_Operations
from utils.SN_ops import SN_Operations
from models import * 
from datetime import datetime

SNO = SN_Operations()

def test_file_registery():

    filemanifest = FileManifest(
        file_id="152",
        file_name="sales_123",
        directory="Sales",
        upload_timestamp=datetime(2026, 2, 10),
        status="DISCOVERED",
        current_stage="DISCOVERY"
    )
    results = SNO.register_file(filemanifest)
    print(results)

#test_file_registery()

def get_data():

    SQL_query = "select * from SALES_ANALYTICS.CONTROL.FILE_INGESTION_MANIFEST "

    results = SNO.Execute_SQL(SQL_query,"Testing file")
    print(results)

#get_data()

def update_manifest(status="PROCESSING",current_stage="INGESTION",file_id="152"):
    
    results = SNO.update_file_status(status,
                        current_stage,
                        file_id
                        )
    print(results)

#update_manifest()