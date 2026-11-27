from b2sdk.v3 import B2Api,InMemoryAccountInfo
from dotenv import load_dotenv, find_dotenv
import os 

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
        


# files = list_files()
# print(files)