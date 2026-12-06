from pydantic import Field, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL

DB_DRIVER: str = "postgresql+psycopg"


class DatabaseConfig(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="DB_")
    #########################################
    # Main Tenant
    #########################################
    host_main: str
    port_main: int
    user_main: str
    pass_main: str
    name_main: str

    #########################################
    # Tenant 1
    #########################################
    host_tenant1: str
    port_tenant1: int
    user_tenant1: str
    pass_tenant1: str
    name_tenant1: str

    @computed_field
    @property
    def SQLA_MAIN_URL(self) -> URL:
        return URL.create(
            drivername=DB_DRIVER,
            username=self.user_main,
            password=self.pass_main,
            host=self.host_main,
            port=self.port_main,
            database=self.name_main,
        )

    @computed_field
    @property
    def SQLA_TENANT1_URL(self) -> URL:
        return URL.create(
            drivername=DB_DRIVER,
            username=self.user_tenant1,
            password=self.pass_tenant1,
            host=self.host_tenant1,
            port=self.port_tenant1,
            database=self.name_tenant1,
        )


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    debug: bool = Field(default=False)
    database: DatabaseConfig
