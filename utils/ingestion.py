from b2sdk.v3 import B2Api,InMemoryAccountInfo
from dotenv import load_dotenv, find_dotenv
import os 
import snowflake.connector 
from pathlib import Path

load_dotenv(find_dotenv())



def get_b2_client():
    """
    Connection to the B2 instance
    """
    KEYID = os.getenv("keyID")
    KEY = os.getenv("applicationKey")

    info=InMemoryAccountInfo()
    b2_api = B2Api(info)
    b2_api.authorize_account(KEYID, KEY,"production")

    return b2_api


def get_bucket():
    "Get the bucket object"
    b2_api = get_b2_client()
    bucket_name = os.getenv("B2_BUCKET_NAME")
    print(bucket_name)

    return b2_api.get_bucket_by_name(bucket_name)


def list_files():
    "Lists the bucket files and medadata"
    files:list = []
    bucket = get_bucket()

    for file_version , folder_name in bucket.ls():
        print(file_version.file_name)
        files.append(file_version.file_name)
    return files
 


def get_connect():
    """
    this function is for the connection with snowflake 
    output :
        conn object 
    """
    return snowflake.connector.connect(
        account="IEVNJSZ-RN17067",
        user="SADIKIYASSINE011@GMAIL.COM",
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        warehouse="SALES_ANALYTICS_WH",
        database="SALES_ANALYTICS",
        schema="RAW",
        role="SAP_OWNER",
        enable_server_session_keep_alive_auto_detection=True,
        )


def upload_to_stage(filepath:str,stage:str="SALES_INTERNAL_STAGE"):
    """
    connect to Snowflake cloud and uploads the data file 
    args:
        filepath : str
        stage: str
    output:
        name of the file , status of the operation
    """
    path = Path(filepath).resolve()
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    with get_connect() as conn:
        with conn.cursor() as cur:
            put_query = f"""
                PUT 'file://{path.as_posix()}'
                @SALES_ANALYTICS.RAW.{stage}
                AUTO_COMPRESS = TRUE
                OVERWRITE = TRUE
            """
            cur.execute(put_query)
            result = cur.fetchall()
        print("Upload:",result)

    

#upload_to_stage(filepath="/home/yassine-workspace/Downloads/Data/dim_campaigns.csv")

