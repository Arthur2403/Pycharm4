from typing import Protocol, runtime_checkable


class Notifier(Protocol):
    def send(self, user_id: int, message: str) -> bool:
        ...

    def close(self) -> None:
        ...


class EmailTransport:
    def send(self, user_id: int, message: str) -> bool:
        print(f"[EmailTransport] user={user_id}: {message}")
        return True

    def close(self) -> None:
        print("[EmailTransport] closed")


class SlackTransport:
    def send(self, user_id: int, message: str) -> bool:
        print(f"[SlackTransport] user={user_id}: {message}")
        return True

    def close(self) -> None:
        print("[SlackTransport] closed")


def send_notification(transport: Notifier, user_id: int, message: str) -> bool:
    return transport.send(user_id, message)


@runtime_checkable
class Drawable(Protocol):
    def draw(self, x: int, y: int) -> None:
        ...

    def resize(self, factor: float) -> None:
        ...


class Circle:
    def draw(self, x: int, y: int) -> None:
        print(f"Малюємо коло в ({x}, {y})")

    def resize(self, factor: float) -> None:
        print(f"Масштабуємо коло на {factor}x")


class Square:
    def draw(self, x: int, y: int) -> None:
        print(f"Малюємо квадрат в ({x}, {y})")


def main() -> None:
    email_tr = EmailTransport()
    slack_tr = SlackTransport()

    print("send_notification(email):", send_notification(email_tr, 10, "Привіт!"))
    print("send_notification(slack):", send_notification(slack_tr, 20, "Оновлення статусу"))
    email_tr.close()
    slack_tr.close()

    circle = Circle()
    square = Square()

    print("\nПеревірка @runtime_checkable Drawable через isinstance:")
    print("  isinstance(circle, Drawable):", isinstance(circle, Drawable))
    print("  isinstance(square, Drawable):", isinstance(square, Drawable))


if __name__ == "__main__":
    main()