def row_sums(matrix):
    if not matrix:
        return []
    result = []
    for row in matrix:
        total = 0
        for value in row:
            total += value
        result.append(total)
    return result


def column_sums(matrix):
    if not matrix:
        return []
    columns = len(matrix[0])
    result = [0] * columns
    for row in matrix:
        for col_index in range(columns):
            result[col_index] += row[col_index]
    return result


def diagonal_pattern(size):
    table = []
    for row in range(size):
        current_row = []
        for column in range(size):
            if row == column:
                current_row.append(0)
            elif row < column:
                current_row.append(1)
            else:
                current_row.append(2)
        table.append(current_row)
    return table


def transform(matrix):
    if not matrix:
        return []
    result = []
    for row in matrix:
        new_row = []
        for value in row:
            if value > 0:
                new_row.append(1)
            elif value < 0:
                new_row.append(-1)
            else:
                new_row.append(0)
        result.append(new_row)
    return result
