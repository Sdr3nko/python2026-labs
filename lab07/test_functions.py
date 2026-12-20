from functions import average, normalize_text, sum_digits, select_numbers

assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12
assert average([]) is None
assert average([2, 4, 6]) == 4
assert abs(average([1, 2]) - 1.5) < 1e-9
assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир"
assert normalize_text("   ") == ""
assert select_numbers([-5, 0, 2, 5], 2) == [0]
assert select_numbers([], 2) == []
assert select_numbers([2, 3, 4, 6, 6, -3], 2) == [3, 6, 6, -3]
assert select_numbers([1, 0, -2], 0) == [1, 0, -2]
numbers = [3, 4, 3]
copy = numbers[:]
select_numbers(numbers, 2)
assert numbers == copy
print("Проверки пройдены")
