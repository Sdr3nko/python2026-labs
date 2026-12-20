seconds = int(input("Секунды: "))
hours = seconds // 3600
minutes = seconds % 3600 // 60
remaining = seconds % 60
print(f"{hours} ч {minutes} мин {remaining} с")
