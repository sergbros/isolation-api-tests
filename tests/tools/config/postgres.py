from pydantic import BaseModel, PostgresDsn


class PostgresClientTestConfig(BaseModel):
    dsn: PostgresDsn    #тип строка подключения
    echo: bool = True   #логирование запросов
