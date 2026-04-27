

def get_number(message):
    while True:
        try:
            number = int(input(message))
            return number
        except ValueError:
            print("Ошибка: нужно ввести число.")


def max_number(a, b):
    if a > b:
        return a
    else:
        return b


def empty_function():
    pass


def even_numbers(n):
    for i in range(n):
        if i % 2 == 0:
            yield i


def test_max_number():
    assert max_number(5, 8) == 8
    assert max_number(10, 3) == 10
    assert max_number(-1, -5) == -1
    assert max_number(7, 7) == 7


a = get_number("Введите первое число: ")
b = get_number("Введите второе число: ")
result = max_number(a, b)
print("Наибольшее число:", result)

for n in even_numbers(17):
    print(n)

test_max_number()
print("Все тесты пройдены")