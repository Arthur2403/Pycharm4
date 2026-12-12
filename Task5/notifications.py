from abc import ABC, abstractmethod


class BaseNotifier(ABC):
    @abstractmethod
    def send(self, user_id: int, message: str) -> bool:
        ...

    @abstractmethod
    def close(self) -> None:
        ...

    def send_bulk(self, user_ids: list[int], message: str) -> dict[int, bool]:
        results: dict[int, bool] = {}
        for uid in user_ids:
            results[uid] = self.send(uid, message)
        return results


class EmailNotifier(BaseNotifier):
    def __init__(self, server: str) -> None:
        self.server = server

    def send(self, user_id: int, message: str) -> bool:
        print(f"[EMAIL] -> user {user_id}: {message}")
        return True

    def close(self) -> None:
        print(f"[EMAIL] Закрито з'єднання з {self.server}")


class SmsNotifier(BaseNotifier):
    def __init__(self, gateway: str) -> None:
        self.gateway = gateway

    def send(self, user_id: int, message: str) -> bool:
        print(f"[SMS] -> user {user_id}: {message}")
        return True

    def close(self) -> None:
        print(f"[SMS] Закрито шлюз {self.gateway}")


class IncompleteNotifier(BaseNotifier):
    def send(self, user_id: int, message: str) -> bool:
        print(f"[INCOMPLETE] -> user {user_id}: {message}")
        return True


def main() -> None:
    try:
        _ = BaseNotifier()  # type: ignore[abstract]
    except TypeError as exc:
        print(f"BaseNotifier() викликав TypeError: {exc}")

    try:
        _ = IncompleteNotifier()  # type: ignore[abstract]
    except TypeError as exc:
        print(f"IncompleteNotifier() викликав TypeError: {exc}")

    email_notifier = EmailNotifier("smtp.example.com")
    sms_notifier = SmsNotifier("twilio")

    print("isinstance(email_notifier, BaseNotifier):", isinstance(email_notifier, BaseNotifier))
    print("BaseNotifier.__abstractmethods__:", BaseNotifier.__abstractmethods__)
    print("EmailNotifier.__abstractmethods__:", EmailNotifier.__abstractmethods__)

    print("\nРозсилка через send_bulk:")
    print("Email bulk:", email_notifier.send_bulk([1, 2], "Привіт!"))
    print("SMS bulk:", sms_notifier.send_bulk([3], "Код підтвердження: 4242"))
    email_notifier.close()
    sms_notifier.close()


if __name__ == "__main__":
    main()