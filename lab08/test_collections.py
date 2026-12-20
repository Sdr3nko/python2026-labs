from collections_lab import word_counts, common_topics, all_topics, totals_by_category, titles_in_category

assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert common_topics(["python", "sql", "python"], ["sql", "git"]) == ["sql"]
assert all_topics(["python", "sql", "python"], ["sql", "git"]) == ["git", "python", "sql"]
assert common_topics([], ["sql"]) == []
assert all_topics([], ["sql", "sql"]) == ["sql"]
records = [{"title": "A", "category": "основное", "amount": 4},
           {"title": "B", "category": "дополнительное", "amount": 2},
           {"title": "C", "category": "основное", "amount": 3}]
copy = [record.copy() for record in records]
assert totals_by_category(records) == {"основное": 7, "дополнительное": 2}
assert titles_in_category(records, "основное") == ["A", "C"]
assert titles_in_category(records, "нет") == []
assert totals_by_category([]) == {}
assert records == copy
print("Проверки пройдены")
