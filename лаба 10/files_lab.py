def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        text = file.read()

    if text == "":
        raise ValueError("Файл пустой")

    lines = text.splitlines()
    if len(lines) == 0:
        raise ValueError("Файл пустой")

    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("Строка 1: нужно два числа")

    try:
        rows = int(header[0])
        columns = int(header[1])
    except ValueError:
        raise ValueError("Строка 1: размеры должны быть целыми числами")

    if rows <= 0 or columns <= 0:
        raise ValueError("Строка 1: размеры должны быть больше нуля")

    data_lines = lines[1:]
    if len(data_lines) != rows:
        raise ValueError(f"Ожидалось {rows} строк данных, а в файле {len(data_lines)}")

    matrix = []
    line_num = 2
    for line in data_lines:
        if line.strip() == "":
            raise ValueError(f"Строка {line_num}: пустая строка")
        parts = line.split()
        if len(parts) != columns:
            raise ValueError(f"Строка {line_num}: ожидалось {columns} чисел")
        row = []
        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                raise ValueError(f"Строка {line_num}: '{part}' не целое число")
        matrix.append(row)
        line_num += 1

    return matrix


def selected_sum(matrix):
    total = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if (i + j) % 2 == 0:
                total += matrix[i][j]
    return total
