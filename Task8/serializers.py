from abc import ABC, abstractmethod
import json
from typing import Protocol


class SerializerProtocol(Protocol):
    def dumps(self, data: object) -> bytes:
        ...

    def loads(self, raw: bytes) -> object:
        ...


class JsonSerializer:
    def dumps(self, data: object) -> bytes:
        return json.dumps(data, ensure_ascii=False).encode("utf-8")

    def loads(self, raw: bytes) -> object:
        return json.loads(raw.decode("utf-8"))


class SimpleSerializer:
    def dumps(self, data: object) -> bytes:
        return str(data).encode("utf-8")

    def loads(self, raw: bytes) -> object:
        return raw.decode("utf-8")


class BaseStorage(ABC):
    def __init__(self, serializer: SerializerProtocol) -> None:
        self._serializer = serializer

    @abstractmethod
    def save(self, key: str, data: object) -> None:
        ...

    @abstractmethod
    def load(self, key: str) -> object | None:
        ...


class InMemoryStorage(BaseStorage):
    def __init__(self, serializer: SerializerProtocol) -> None:
        super().__init__(serializer)
        self._data: dict[str, bytes] = {}

    def save(self, key: str, data: object) -> None:
        self._data[key] = self._serializer.dumps(data)

    def load(self, key: str) -> object | None:
        raw = self._data.get(key)
        if raw is None:
            return None
        return self._serializer.loads(raw)


def main() -> None:
    json_storage = InMemoryStorage(JsonSerializer())
    json_storage.save("user", {"name": "Іван", "active": True})
    json_storage.save("scores", [10, 20, 30])
    print("JsonSerializer -> user:", json_storage.load("user"))
    print("JsonSerializer -> scores:", json_storage.load("scores"))

    simple_storage = InMemoryStorage(SimpleSerializer())
    simple_storage.save("greeting", "Hello, world!")
    simple_storage.save("count", 42)
    print("\nSimpleSerializer -> greeting:", simple_storage.load("greeting"))
    print("SimpleSerializer -> count:", simple_storage.load("count"))


if __name__ == "__main__":
    main()