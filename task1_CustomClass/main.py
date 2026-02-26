import doctest
import book
import car
import student

if __name__ == "__main__":
    doctest.testmod(book)
    doctest.testmod(car)
    doctest.testmod(student)

    my_book = book.Book("Преступление и наказание", "Федор Достоевский", 672)
    my_car = car.Car("Lada", "Vesta", 2023, 5000)
    my_student = student.Student("Анна Смирнова", 19, 4.7)

    print(my_book)
    print(my_car)
    print(my_student)