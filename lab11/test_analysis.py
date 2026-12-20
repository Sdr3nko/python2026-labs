import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analysis import validate_todos, completion_counts, top_users, leader_tasks, select_tasks

todos = json.loads(Path(__file__).with_name("todos.json").read_text(encoding="utf-8"))
validate_todos(todos)
assert completion_counts(todos) == {5: 2, 10: 2}
assert top_users(completion_counts(todos)) == [5, 10]
assert [task["id"] for task in leader_tasks(todos)] == [1, 3, 4, 5]
assert top_users({}) == []
assert top_users({5: 0}) == []
assert leader_tasks([]) == []
assert leader_tasks([todos[1]]) == []
assert top_users({5: 1, 10: 2}) == [10]
assert completion_counts([todos[1]]) == {5: 0}
assert [task["id"] for task in select_tasks(todos, 5, 5)] == [2]
assert select_tasks(todos, 5, 6) == []
assert select_tasks(todos, 999, 0) == []
assert select_tasks(todos, 10, 0) == []
old = [task.copy() for task in todos]
select_tasks(todos, 5, 0)
assert todos == old
for bad in [{}, [todos[0], todos[0]], [{"id": 1, "title": "x", "completed": False}],
            [dict(todos[0], completed="false")], [dict(todos[0], id=True)]]:
    try:
        validate_todos(bad)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"
with TemporaryDirectory() as directory:
    path = Path(directory) / "test.json"
    selected = leader_tasks(todos)
    path.write_text(json.dumps(selected, ensure_ascii=False), encoding="utf-8")
    assert json.loads(path.read_text(encoding="utf-8")) == selected
print("Проверки пройдены")
