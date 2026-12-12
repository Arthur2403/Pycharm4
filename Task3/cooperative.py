class A:
    def greet(self) -> str:
        return "A"


class B(A):
    def greet(self) -> str:
        return f"B -> {super().greet()}"


class C(A):
    def greet(self) -> str:
        return f"C -> {super().greet()}"


class D(B, C):
    def greet(self) -> str:
        return f"D -> {super().greet()}"


class GraphicElement:
    def __init__(self, color: str = "black", **kwargs) -> None:
        super().__init__(**kwargs)
        self.color = color


class ClickableElement:
    def __init__(self, on_click: str = "none", **kwargs) -> None:
        super().__init__(**kwargs)
        self.on_click = on_click


class Button(GraphicElement, ClickableElement):
    def __init__(self, label: str, **kwargs) -> None:
        super().__init__(**kwargs)
        self.label = label


def main() -> None:
    print("D.__mro__:", [cls.__name__ for cls in D.__mro__])
    print("D().greet():", D().greet())

    print("\nButton.__mro__:", [cls.__name__ for cls in Button.__mro__])
    btn = Button(label="OK", color="blue", on_click="submit")
    print("Атрибути btn:", vars(btn))


if __name__ == "__main__":
    main()