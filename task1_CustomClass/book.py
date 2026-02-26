import doctest

class Book:
    def __init__(self, title: str, author: str, pages: int):
        if not isinstance(title, str):
            raise TypeError("Название книги должно быть строкой")
        if not title.strip():
            raise ValueError("Название книги не может быть пустым")
        self.title = title

        if not isinstance(author, str):
            raise TypeError("Имя автора должно быть строкой")
        if not author.strip():
            raise ValueError("Имя автора не может быть пустым")
        self.author = author

        if not isinstance(pages, int):
            raise TypeError("Количество страниц должно быть целым числом")
        if pages <= 0:
            raise ValueError("Количество страниц должно быть положительным числом")
        self.pages = pages

    def is_big_book(self) -> bool:
        return self.pages > 500

    def get_reading_time(self, pages_per_hour: int) -> float:
        if not isinstance(pages_per_hour, (int, float)):
            raise TypeError("Скорость чтения должна быть числом")
        if pages_per_hour <= 0:
            raise ValueError("Скорость чтения должна быть положительным числом")

        return round(self.pages / pages_per_hour, 2)

    def __str__(self) -> str:
        return f'Книга "{self.title}" автора {self.author}, {self.pages} стр.'

if __name__ == "__main__":
    doctest.testmod()