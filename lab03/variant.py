percent = int(input("Наличие товара от плана, %: "))
if percent < 0 or percent > 100:
    print("Ошибка диапазона")
elif percent <= 19:
    print("Малый запас")
elif percent <= 64:
    print("Средний запас")
else:
    print("Большой запас")
