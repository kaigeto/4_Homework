def append_to_file(text, filename):

    with open(filename, 'a', encoding='utf-8') as file:
        # Добавляем текст с новой строки
        file.write(text + '\n')

    print(f"Содержимое четных строк файла {filename}:")
    with open(filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()

        for index, line in enumerate(lines, 1):  # начинаем счет с 1
            if index % 2 == 0:  # проверяем, чётный ли номер строки
                print(f"Строка {index}: {line.strip()}")

if __name__ == "__main__":
    with open("example.txt", 'w', encoding='utf-8') as f:
        f.write("Первая строка\n")
        f.write("Вторая строка\n")
        f.write("Третья строка\n")
        f.write("Четвертая строка\n")

    print("Исходное содержимое файла:")
    with open("example.txt", 'r', encoding='utf-8') as f:
        print(f.read())
    print("-" * 40)

    append_to_file("Пятая строка", "example.txt")

    print("-" * 40)
    print("Итоговое содержимое файла:")
    with open("example.txt", 'r', encoding='utf-8') as f:
        print(f.read())