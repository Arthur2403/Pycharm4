class Vehicle:
    def __init__(self, brand: str, year: int) -> None:
        self.brand = brand
        self.year = year

    def start_engine(self) -> str:
        return f"Двигун {self.brand} ({self.year}) запущено."

    def __repr__(self) -> str:
        return f"{type(self).__name__}(brand={self.brand!r}, year={self.year})"


class Car(Vehicle):
    def __init__(self, brand: str, year: int, num_doors: int = 4) -> None:
        super().__init__(brand, year)
        self.num_doors = num_doors

    def start_engine(self) -> str:
        base_msg = super().start_engine()
        return f"{base_msg} [Перевірка ременів безпеки]"

    def __repr__(self) -> str:
        return (
            f"Car(brand={self.brand!r}, year={self.year}, "
            f"num_doors={self.num_doors})"
        )


class ElectricCar(Car):
    def __init__(
        self, brand: str, year: int, battery_kwh: float, num_doors: int = 4
    ) -> None:
        super().__init__(brand, year, num_doors=num_doors)
        self.battery_kwh = battery_kwh

    def start_engine(self) -> str:
        return f"{self.brand}: Тихий запуск. Заряд: 100%"

    def charge(self, kwh: float) -> None:
        self.battery_kwh += kwh
        print(f"Заряджено +{kwh} кВт·год. Поточна ємність: {self.battery_kwh} кВт·год.")

    def __repr__(self) -> str:
        return (
            f"ElectricCar(brand={self.brand!r}, year={self.year}, "
            f"battery_kwh={self.battery_kwh}, num_doors={self.num_doors})"
        )


def main() -> None:
    fleet: list[Vehicle] = [
        Vehicle("MAN", 2018),
        Car("Toyota", 2022, num_doors=4),
        ElectricCar("Tesla", 2024, battery_kwh=75.0),
    ]

    for item in fleet:
        print(f"{item!r} -> {item.start_engine()}")

    electric = fleet[2]
    if isinstance(electric, ElectricCar):
        electric.charge(15.0)


if __name__ == "__main__":
    main()