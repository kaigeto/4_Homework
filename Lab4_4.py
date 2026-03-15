def simple_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Функция {func.__name__} вызвана с args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"Результат: {result}")
        return result
    return wrapper

@simple_decorator
def rectangle_area(length, width):
    return length * width

# Проверка
rectangle_area(5, 10)
rectangle_area(length=7, width=3)