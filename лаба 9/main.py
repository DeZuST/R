from table import row_sums, column_sums, diagonal_pattern, transform


def print_table(matrix):
    for row in matrix:
        print(*row)


if __name__ == "__main__":
    rows = int(input("Количество строк: "))
    columns = int(input("Количество столбцов: "))
    matrix = []
    for i in range(rows):
        row = [int(part) for part in input(f"Строка {i + 1}: ").split()]
        while len(row) != columns:
            print(f"Нужно ровно {columns} чисел")
            row = [int(part) for part in input("Повторите строку: ").split()]
        matrix.append(row)

    print("Суммы строк:", row_sums(matrix))
    print("Суммы столбцов:", column_sums(matrix))

    new_matrix = transform(matrix)
    print("\nИсходная таблица:")
    print_table(matrix)
    print("\nНовая таблица:")
    print_table(new_matrix)

    size = int(input("\nРазмер диагонального узора: "))
    while size < 1:
        print("Размер должен быть больше 0")
        size = int(input("Размер диагонального узора: "))
    print("Диагональный узор:")
    print_table(diagonal_pattern(size))
