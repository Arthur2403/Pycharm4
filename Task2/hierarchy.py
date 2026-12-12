class Vehicle:
    def __init__(self, brand: str, year: int) -> None:
        self.brand = brand
        self.year = year


class Car(Vehicle):
    def __init__(self, brand: str, year: int, num_doors: int = 4) -> None:
        super().__init__(brand, year)
        self.num_doors = num_doors


class ElectricCar(Car):
    def __init__(
        self, brand: str, year: int, battery_kwh: float, num_doors: int = 4
    ) -> None:
        super().__init__(brand, year, num_doors=num_doors)
        self.battery_kwh = battery_kwh


def get_all_subclasses(cls: type) -> list[type]:
    result: list[type] = []
    for sub in cls.__subclasses__():
        result.append(sub)
        result.extend(get_all_subclasses(sub))
    return result


def main() -> None:
    print("ElectricCar.__base__:", ElectricCar.__base__)
    print("ElectricCar.__bases__:", ElectricCar.__bases__)
    print("ElectricCar.__mro__:", ElectricCar.__mro__)
    print("Vehicle.__subclasses__():", Vehicle.__subclasses__())
    print("Car.__subclasses__():", Car.__subclasses__())
    print("Усі нащадки Vehicle рекурсивно:", get_all_subclasses(Vehicle))

    tesla = ElectricCar("Tesla", 2024, 75.0)
    print("\nПеревірки isinstance для tesla:")
    print("  isinstance(tesla, ElectricCar):", isinstance(tesla, ElectricCar))
    print("  isinstance(tesla, Car):", isinstance(tesla, Car))
    print("  isinstance(tesla, Vehicle):", isinstance(tesla, Vehicle))
    print("  isinstance(tesla, object):", isinstance(tesla, object))

    print("\nПеревірки issubclass:")
    print("  issubclass(ElectricCar, Car):", issubclass(ElectricCar, Car))
    print("  issubclass(ElectricCar, Vehicle):", issubclass(ElectricCar, Vehicle))
    print("  issubclass(Car, ElectricCar):", issubclass(Car, ElectricCar))
    print("  issubclass(Vehicle, object):", issubclass(Vehicle, object))


if __name__ == "__main__":
    main()