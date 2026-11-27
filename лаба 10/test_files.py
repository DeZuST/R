from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum
from main import make_report


with TemporaryDirectory() as directory:
    folder = Path(directory)
    path = folder / "matrix.txt"

    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]

    path.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(path) == [[0]]

    path.write_text("2 3\n1 -2 3\n4 0 -6\n", encoding="utf-8")
    m = read_matrix(path)
    assert m == [[1, -2, 3], [4, 0, -6]]
    assert selected_sum(m) == 4
    assert selected_sum([[5]]) == 5
    assert selected_sum([]) == 0

    path.write_text("", encoding="utf-8")
    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    path.write_text("0 3\n", encoding="utf-8")
    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    path.write_text("1 2\n1\n", encoding="utf-8")
    try:
        read_matrix(path)
    except ValueError as err:
        assert "2" in str(err)
    else:
        assert False, "Ошибка не обнаружена"

    path.write_text("1 2\n1 x\n", encoding="utf-8")
    try:
        read_matrix(path)
    except ValueError as err:
        assert "2" in str(err)
    else:
        assert False, "Ошибка не обнаружена"

    path.write_text("1 1\n1\n2\n", encoding="utf-8")
    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    try:
        read_matrix(folder / "no_file.txt")
    except FileNotFoundError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    report = folder / "report.txt"
    report.write_text("Старый отчёт\n", encoding="utf-8")
    path.write_text("1 2\n1 x\n", encoding="utf-8")
    assert make_report(path, report) is False
    assert report.read_text(encoding="utf-8") == "Старый отчёт\n"

print("Тесты пройдены")
