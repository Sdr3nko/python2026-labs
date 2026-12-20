a = int(input("Первое: "))
b = int(input("Второе: "))
c = int(input("Третье: "))
smallest = a
if b < smallest:
    smallest = b
if c < smallest:
    smallest = c
print(smallest)
