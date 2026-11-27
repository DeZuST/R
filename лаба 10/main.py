from pathlib import Path
from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums


def read_positive_integer():
    while True:
        text = input("Введите положительное целое число: ").strip()
        try:
            number = int(text)
        except ValueError:
            print("Это не целое число")
            continue
        if number <= 0:
            print("Число должно быть больше нуля")
            continue
        return number


def make_report(input_path, report_path):
    try:
        matrix = read_matrix(input_path)
    except FileNotFoundError:
        print(f"Файл {input_path.name} не найден")
        return False
    except UnicodeError:
        print(f"Ошибка кодировки файла {input_path.name}")
        return False
    except ValueError as error:
        print(f"Ошибка формата: {error}")
        return False
    except OSError as error:
        print(f"Ошибка чтения файла: {error}")
        return False

    r_sums = row_sums(matrix)
    c_sums = column_sums(matrix)
    var_sum = selected_sum(matrix)

    row_line = "Суммы строк: " + " ".join([str(x) for x in r_sums])
    col_line = "Суммы столбцов: " + " ".join([str(x) for x in c_sums])
    var_line = f"Результат варианта: {var_sum}"

    try:
        with open(report_path, "w", encoding="utf-8") as file:
            file.write(row_line + "\n")
            file.write(col_line + "\n")
            file.write(var_line + "\n")
    except OSError as error:
        print(f"Ошибка записи отчёта: {error}")
        return False

    print("Отчёт записан в report.txt")
    return True


if __name__ == "__main__":
    n = read_positive_integer()
    print("Введено:", n)

    folder = Path(__file__).resolve().parent
    make_report(folder / "matrix.txt", folder / "report.txt")
