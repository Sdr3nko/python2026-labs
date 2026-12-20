def word_counts(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts

def show_counts(counts):
    for word in sorted(counts):
        print(word, counts[word])

def common_topics(first, second):
    return sorted(set(first) & set(second))

def all_topics(first, second):
    return sorted(set(first) | set(second))

def totals_by_category(records):
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals

def titles_in_category(records, category):
    return [record["title"] for record in records if record["category"] == category]

def main():
    show_counts(word_counts(input("Текст: ")))
    first = input("Темы первого: ").lower().split()
    second = input("Темы второго: ").lower().split()
    print("Общие:", common_topics(first, second))
    print("Все:", all_topics(first, second))
    record = {"title": "Семинар", "hours": 2}
    record["hours"] = 3
    record["completed"] = False
    pair = (record["title"], record["hours"])
    title, hours = pair
    print(title, hours)
    records = [
        {"title": "Книжная встреча", "category": "культура", "amount": 12},
        {"title": "Турнир", "category": "спорт", "amount": 20},
        {"title": "Лекция", "category": "учёба", "amount": 15},
        {"title": "Концерт", "category": "культура", "amount": 30},
        {"title": "Эстафета", "category": "спорт", "amount": 8},
    ]
    totals = totals_by_category(records)
    for category in sorted(totals):
        print(category, totals[category])
    print(titles_in_category(records, input("Категория: ")))

if __name__ == "__main__":
    main()
