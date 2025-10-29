import os
from functools import lru_cache


class Settings:
    def __init__(self) -> None:
        self.app_env = os.getenv("APP_ENV", "local")
        self.app_name = os.getenv("APP_NAME", "Fleet Tracking API")
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.aws_region = os.getenv("AWS_REGION", "us-east-1")
        self.ddb_table = os.getenv("DDB_TABLE", "fleet-gps-events")
        self.s3_bucket = os.getenv("S3_BUCKET", "fleet-tracking-raw")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


