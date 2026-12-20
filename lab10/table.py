def row_sums(matrix):
    return [sum(row) for row in matrix]

def column_sums(matrix):
    if not matrix:
        return []
    return [sum(row[i] for row in matrix) for i in range(len(matrix[0]))]

def diagonal_pattern(size):
    return [[0 if row == column else 1 if row < column else 2
             for column in range(size)] for row in range(size)]

def transform(matrix):
    return [[number ** 2 if -2 <= number <= 3 else number
             for number in row] for row in matrix]
