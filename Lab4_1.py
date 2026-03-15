from math import factorial

squares = [i**2 for i in range(1, 11)]
print("1.", squares)

days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
days_dict = {day: index + 1 for index, day in enumerate(days)}
print("2.", days_dict)

libraries = ["Django", "FastAPI", "Numpy", "PYTHON", "Pandas", "FASTAPI", "Python", "random"]
tags_set = {lib.lower() for lib in libraries}
print("3.", tags_set)

numbers = [1, 3, 4, 87, 98, 15, 7, 4]
even_numbers = [num for num in numbers if num % 2 == 0]
print("4.", even_numbers)

factorial_dict = {num: factorial(num) for num in range(1, 6)}
print("5.", factorial_dict)

def custom_factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

factorial_dict_custom = {num: custom_factorial(num) for num in range(1, 6)}
print("5. (альтернативный)", factorial_dict_custom)