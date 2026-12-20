a = float(input("Первое число: "))
b = float(input("Второе число: "))
operation = input("Операция: ")
if operation == "+":
    print(f"{a + b:.2f}")
elif operation == "-":
    print(f"{a - b:.2f}")
elif operation == "*":
    print(f"{a * b:.2f}")
elif operation == "/":
    if b == 0:
        print("Деление на ноль запрещено")
    else:
        print(f"{a / b:.2f}")
else:
    print("Неизвестная операция")
