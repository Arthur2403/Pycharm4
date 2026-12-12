from abc import ABC, abstractmethod


class DataStore(ABC):
    @property
    @abstractmethod
    def connection_string(self) -> str:
        ...

    @classmethod
    @abstractmethod
    def from_config(cls, config: dict) -> "DataStore":
        ...

    @staticmethod
    @abstractmethod
    def validate_config(config: dict) -> bool:
        ...

    @abstractmethod
    def execute(self, query: str) -> list:
        ...


class PostgresStore(DataStore):
    def __init__(self, host: str, port: int, db: str) -> None:
        self._conn_str = f"postgresql://{host}:{port}/{db}"

    @property
    def connection_string(self) -> str:
        return self._conn_str

    @classmethod
    def from_config(cls, config: dict) -> "PostgresStore":
        if not cls.validate_config(config):
            raise ValueError("Некоректна конфігурація: потрібні ключі 'host' та 'db'.")
        host = str(config["host"])
        port = int(config.get("port", 5432))
        db = str(config["db"])
        return cls(host=host, port=port, db=db)

    @staticmethod
    def validate_config(config: dict) -> bool:
        return isinstance(config, dict) and "host" in config and "db" in config

    def execute(self, query: str) -> list:
        print(f"[PG] Виконання запиту: {query}")
        return []


def main() -> None:
    sample_config = {"host": "localhost", "db": "mydb"}
    print("validate_config:", PostgresStore.validate_config(sample_config))

    store = PostgresStore.from_config(sample_config)
    print("connection_string:", store.connection_string)
    rows = store.execute("SELECT 1")
    print("Результат execute:", rows)


if __name__ == "__main__":
    main()