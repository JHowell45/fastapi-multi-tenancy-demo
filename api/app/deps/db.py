from collections.abc import Generator
from enum import Enum, auto

from sqlalchemy import create_engine
from sqlalchemy.orm import Session


class DatabaseTenant(Enum):
    MainTenant = auto()
    Tenant2 = auto()


engines = {
    DatabaseTenant.MainTenant: create_engine(),
    DatabaseTenant.Tenant2: create_engine(),
}


def tenant_scoped_session(
    db_tenant: DatabaseTenant, schema_name: str
) -> Generator[Session]:
    with Session(
        engines[db_tenant],
        execution_options={"schema_translate_map": {None: schema_name}},
    ) as session:
        yield session
