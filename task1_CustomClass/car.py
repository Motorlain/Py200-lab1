import doctest

class Car:
    def __init__(self, brand: str, model: str, year: int, mileage: float):
        if not isinstance(brand, str):
            raise TypeError("Марка должна быть строкой")
        if not brand.strip():
            raise ValueError("Марка не может быть пустой")
        self.brand = brand

        if not isinstance(model, str):
            raise TypeError("Модель должна быть строкой")
        if not model.strip():
            raise ValueError("Модель не может быть пустой")
        self.model = model

        if not isinstance(year, int):
            raise TypeError("Год выпуска должен быть целым числом")
        if year < 1886 or year > 2026:  # первый автомобиль изобретен в 1886
            raise ValueError("Некорректный год выпуска")
        self.year = year

        if not isinstance(mileage, (int, float)):
            raise TypeError("Пробег должен быть числом")
        if mileage < 0:
            raise ValueError("Пробег не может быть отрицательным")
        self.mileage = mileage

    def is_new(self) -> bool:
        return self.mileage < 100

    def add_mileage(self, km: float) -> None:
        if not isinstance(km, (int, float)):
            raise TypeError("Пробег должен быть числом")
        if km < 0:
            raise ValueError("Пробег не может быть отрицательным")

        self.mileage += km

    def __str__(self) -> str:
        return f"{self.brand} {self.model}, {self.year} года, пробег {self.mileage} км"

if __name__ == "__main__":
    doctest.testmod()