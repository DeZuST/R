from table import column_sums, diagonal_pattern, row_sums, transform


rect = [[1, 2, 3], [4, 5, 6]]
rect_copy = [row.copy() for row in rect]
assert row_sums(rect) == [6, 15]
assert column_sums(rect) == [5, 7, 9]
assert rect == rect_copy

single = [[7]]
assert row_sums(single) == [7]
assert column_sums(single) == [7]
assert diagonal_pattern(1) == [[0]]

tall = [[1], [-1], [0]]
assert row_sums(tall) == [1, -1, 0]
assert column_sums(tall) == [0]

assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0],
]

control = [[-2, 0, 3], [4, -5, 6]]
control_copy = [row.copy() for row in control]
result = transform(control)
assert result == [[-1, 0, 1], [1, -1, 1]]

result[0][0] = 99
assert control == control_copy

print("Все проверки лабораторной работы 9 пройдены")
