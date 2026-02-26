import doctest

class Student:
    def __init__(self, name: str, age: int, grade: float):
        if not isinstance(name, str):
            raise TypeError("Имя должно быть строкой")
        if not name.strip():
            raise ValueError("Имя не может быть пустым")
        self.name = name

        if not isinstance(age, int):
            raise TypeError("Возраст должен быть целым числом")
        if age < 16 or age > 100:
            raise ValueError("Некорректный возраст студента")
        self.age = age

        if not isinstance(grade, (int, float)):
            raise TypeError("Средний балл должен быть числом")
        if grade < 2.0 or grade > 5.0:
            raise ValueError("Средний балл должен быть от 2.0 до 5.0")
        self.grade = grade

    def is_excellent(self) -> bool:
        return self.grade >= 4.8

    def increase_grade(self, points: float) -> None:
        if not isinstance(points, (int, float)):
            raise TypeError("Добавляемые баллы должны быть числом")
        if points < 0:
            raise ValueError("Добавляемые баллы не могут быть отрицательными")

        new_grade = self.grade + points
        if new_grade > 5.0:
            self.grade = 5.0
        else:
            self.grade = round(new_grade, 2)

    def __str__(self) -> str:
        return f"Студент {self.name}, {self.age} лет, средний балл: {self.grade}"

if __name__ == "__main__":
    doctest.testmod()