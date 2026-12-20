from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum
from main import write_report

with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    output = Path(directory) / "report.txt"
    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]
    path.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(path) == [[0]]
    assert selected_sum([[1, -2, 3], [4, 0, -6]]) == 0
    assert selected_sum([[1, 5, 6, 8], [-1, -2, 3, 0]]) == 13
    for bad in ["", "0 3\n", "1 2\n1\n", "1 2\n1 x\n",
                "1 1\n1\n2\n", "1 1\n1\n\n"]:
        path.write_text(bad, encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError:
            pass
        else:
            assert False, "Ошибка не обнаружена"
    output.write_text("Старый отчёт", encoding="utf-8")
    try:
        write_report(path, output)
    except ValueError:
        pass
    else:
        assert False
    assert output.read_text(encoding="utf-8") == "Старый отчёт"
    try:
        read_matrix(Path(directory) / "missing.txt")
    except FileNotFoundError:
        pass
    else:
        assert False
print("Проверки пройдены")
