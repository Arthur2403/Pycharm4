class A:
    pass


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


class E(C):
    pass


class F(D, E):
    pass

def main() -> None:
    for cls in [A, B, C, D, E, F]:
        print(f"{cls.__name__}: {[c.__name__ for c in cls.__mro__]}")

    print("\nПеревірка суперечливої ієрархії class X(A, B):")
    try:
        ns = type("X", (A, B), {})
        print("Створено клас:", ns)
    except TypeError as exc:
        print(f"Спіймано TypeError: {exc}")


if __name__ == "__main__":
    main()