import dagster as dg
from utils.B2_ops import list_files




class FileDiscoveryConfig(dg.Config):
    files:list[str]



@dg.asset
def file_discovery(config:FileDiscoveryConfig):
    print(config.files) 










