from dotenv import load_dotenv, find_dotenv
import os 
import snowflake.connector 
from pathlib import Path

load_dotenv(find_dotenv())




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



def Copy_to_Raw(filename:str,
                table_name:str,
                stage:str = "SALES_INTERNAL_STAGE"
                ):
    """
    Copies File Data from the Snowflake stage to the 
    Specified Raw Table 

    args:
        filename:str    - the file storing the data 
        tables_name:str - the table name where the data will be stored  
        stage:str       - the stage where the data file lives 
    """
    Copy_query=f"""
        COPY INTO SALES_ANALYTICS.RAW.{table_name}
        FROM @SALES_ANALYTICS.RAW.{stage}
        FILES = ('{filename}.csv.gz')
        FILE_FORMAT = (
            FORMAT_NAME = 'SALES_ANALYTICS.RAW.CSV_FILE_FORMAT'
        )
        ON_ERROR = 'ABORT_STATEMENT'
        """
    with get_connect() as conn:
        with conn.cursor() as cur:
            cur.execute(Copy_query)
            result = cur.fetchall()
        print("Copy results:",result)


    
       
# Copy_to_Raw("dim_campaigns","DIM_CAMPAIGNS")

# upload_to_stage(filepath="/home/yassine-workspace/Downloads/Data/dim_campaigns.csv")

