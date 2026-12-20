from table import row_sums, column_sums, diagonal_pattern, transform

assert row_sums([[1, 2, 3], [4, 5, 6]]) == [6, 15]
assert column_sums([[1, 2, 3], [4, 5, 6]]) == [5, 7, 9]
assert row_sums([[7]]) == column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]
assert row_sums([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]
assert row_sums([]) == column_sums([]) == transform([]) == []
assert diagonal_pattern(3) == [[0, 1, 1], [2, 0, 1], [2, 2, 0]]
matrix = [[-2, 0, 3], [4, -5, 6]]
result = transform(matrix)
assert result == [[4, 0, 9], [4, -5, 6]]
result[0][0] = 100
assert matrix == [[-2, 0, 3], [4, -5, 6]]
print("Проверки пройдены")
