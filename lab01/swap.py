first_room = input("Первая аудитория: ")
second_room = input("Вторая аудитория: ")
print("До:", first_room, second_room)
temporary = first_room
first_room = second_room
second_room = temporary
print("После:", first_room, second_room)
