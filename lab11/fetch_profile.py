import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

def fetch_profile(login):
    login = login.strip()
    if not login:
        raise ValueError("Логин не должен быть пустым")
    url = "https://api.github.com/users/" + quote(login, safe="")
    request = Request(url, headers={"Accept": "application/vnd.github+json",
                                    "User-Agent": "python-course-lab11"})
    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Ответ не похож на профиль")
    return data

def main():
    folder = Path(__file__).resolve().parent
    try:
        if input("Источник (1 — сеть, 2 — локальный пример): ") == "2":
            data = json.loads((folder / "profile_sample.json").read_text(encoding="utf-8"))
            print("Учебный локальный профиль:", data["login"])
        else:
            data = fetch_profile(input("Логин GitHub: "))
            (folder / "profile.json").write_text(json.dumps(data, ensure_ascii=False, indent=2),
                                                 encoding="utf-8")
            print("Профиль сохранён:", data["login"])
    except HTTPError as error:
        print("HTTP:", error.code)
    except (URLError, TimeoutError, socket.timeout):
        print("Не удалось получить ответ по сети")
    except (ValueError, UnicodeError) as error:
        print("Ошибка данных:", error)
    except OSError as error:
        print("Ошибка доступа:", error)

if __name__ == "__main__":
    main()
