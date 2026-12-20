text = input("Текст: ")
count = 0
for word in text.split():
    word = word.strip(".,!?;:").lower()
    if word and len(word) % 2 == 0:
        print(word)
        count += 1
if count == 0:
    print("Нет совпадений")
print("Количество:", count)
