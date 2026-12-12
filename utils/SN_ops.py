from dotenv import load_dotenv, find_dotenv
import os 
from pytest import param
import snowflake.connector
from loguru import logger 
from pathlib import Path
from models import FileManifest,File

load_dotenv(find_dotenv())


class SN_Operations:
    def __init__(self) -> None:
        pass

    def get_connect(self):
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


    def Execute_SQL(self,SQL_query:str,query_type:str,params=None):
        """
        Executes SQL in Snowflake

        args:
            SQL_Query : str = the SQL query you want to execute 
            query_type: the Type or the or the objective of the Query lIKE A Copy , Ingection , Analytics , Fetching Data
        """

        with self.get_connect() as conn:
            with conn.cursor() as curr:
                curr.execute(SQL_query,params=params)
                results = curr.fetchall()
        logger.info("Execution Results of {}: {}", query_type, results)        

        return results 
    
    
    def upload_to_stage(self,filepath:Path,stage:str="SALES_INTERNAL_STAGE"):
        """
        connect to Snowflake cloud and uploads the data file 

        args:
            filepath : str
            stage: str    
        output:
            name of the file , status of the operation
        """
        filepath = filepath.resolve()
        if not filepath.is_file():
            raise FileNotFoundError(f"File not found: {filepath}")
        put_query = f"""
                PUT 'file://{filepath}'
                @SALES_ANALYTICS.RAW.{stage}
                AUTO_COMPRESS = TRUE
                OVERWRITE = TRUE
                """
        self.Execute_SQL(put_query,"Put Operation")


    def Copy_to_Raw(self,stg_filename,
                    table_name:str,
                    stage:str = "SALES_INTERNAL_STAGE"
                    )->list[tuple]:
        """
        Copies File Data from the Snowflake stage to the 
        Specified Raw Table 

        args:
            filename:str    - the file storing the data 
            tables_name:str - the table name where the data will be stored  
            stage:str       - the stage where the data file lives 
        """
        prefix = {"sales"   :"SALES_FACT",
                  "compaign":"DIM_CAMPAIGNS"}
        key = table_name.lower()

        
        Copy_query = f"""
            COPY INTO SALES_ANALYTICS.RAW.{prefix[key]}
            FROM @SALES_ANALYTICS.RAW.{stage}
            FILES = ('{stg_filename}.gz')
            FILE_FORMAT = (
                FORMAT_NAME = 'SALES_ANALYTICS.RAW.CSV_FILE_FORMAT'
            )
            MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE
            INCLUDE_METADATA = (
                SOURCE_FILE = METADATA$FILENAME
            )
            ON_ERROR = 'ABORT_STATEMENT'
        """
        result = self.Execute_SQL(Copy_query,"Copy Operation")
        return result


    def register_file(self,file:FileManifest):
        """
        Registers the File MetaData in the FILE_INGESTION_MANIFEST 
        """
        Manifest_query = """
            MERGE INTO SALES_ANALYTICS.CONTROL.FILE_INGESTION_MANIFEST AS target
            USING (
                SELECT
                    %s AS FILE_ID,
                    %s AS FILE_NAME,
                    %s AS UPLOADED_AT,
                    %s AS STATUS,
                    %s AS CURRENT_STAGE,
                    %s AS DAGSTER_RUN_ID,
                    %s AS DISCOVERED_AT
            ) AS source
            ON target.FILE_ID = source.FILE_ID

            WHEN NOT MATCHED THEN INSERT (
                FILE_ID,
                FILE_NAME,
                UPLOADED_AT,
                STATUS,
                CURRENT_STAGE,
                DAGSTER_RUN_ID,
                DISCOVERED_AT
            )
            VALUES (
                source.FILE_ID,
                source.FILE_NAME,
                source.UPLOADED_AT,
                source.STATUS,
                source.CURRENT_STAGE,
                DAGSTER_RUN_ID,
                DISCOVERED_AT
            )
        """

        params = (
            file.file_id,
            file.file_name,
            file.upload_timestamp,
            file.status,
            file.current_stage,
            file.dagster_run_id,
            file.discovered_at
        )

        results = self.Execute_SQL(
            Manifest_query,
            "File Registery",
            params
        )
        return results

    
    def get_registered_file_ids(self) -> set[str]:
        """
        Fetchs File_ids in the FILE_INGESTION_MANIFEST
        """
        query = """
            SELECT FILE_ID
            FROM SALES_ANALYTICS.CONTROL.FILE_INGESTION_MANIFEST
        """

        try:
            rows = self.Execute_SQL(query,"Manifest Query")
            file_ids = {row[0] for row in rows}

            logger.info("Retrieved {} registered file IDs", len(file_ids))

            return file_ids

        except Exception:
            logger.exception("Failed to retrieve registered file IDs")
            raise


    def update_file_status(self,status: str,
                           current_stage: str,
                           file_id: str,
                           error_message: str | None = None
                           ):
        """
        Updates the File status in the manifest
        """
        Update_query = """
            UPDATE SALES_ANALYTICS.CONTROL.FILE_INGESTION_MANIFEST
            SET 
                STATUS = %s,
                CURRENT_STAGE = %s,
                ERROR_MESSAGE = %s
            WHERE FILE_ID = %s
        """

        params = (status,
                  current_stage,
                  error_message,
                  file_id)
        results = self.Execute_SQL(Update_query,"Update status",params)

        return results








        

    
       
# Copy_to_Raw("dim_campaigns","DIM_CAMPAIGNS")
# upload_to_stage(filepath="/home/yassine-workspace/Downloads/Data/dim_campaigns.csv")

