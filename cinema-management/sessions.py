def add_session(s, m, h):
    if not m:
        print("Нет фильмов")
        return

    if not h:
        print("Нет залов")
        return

    for x in m:
        print(f"{x['id']} | {x['title']}")

    try:
        mi = int(input("ID фильма: "))
    except ValueError:
        print("Нужно число")
        return

    movie = next((x for x in m if x["id"] == mi), None)
    if not movie:
        print("Нет фильма")
        return

    for x in h:
        print(f"{x['id']} | {x['name']}")

    try:
        hi = int(input("ID зала: "))
    except ValueError:
        print("Нужно число")
        return

    hall = next((x for x in h if x["id"] == hi), None)
    if not hall:
        print("Нет зала")
        return

    date = input("Дата (ДД.ММ.ГГГГ): ").strip()
    time = input("Время (ЧЧ:ММ): ").strip()

    if not date or not time:
        print("Пусто")
        return

    i = max([x["id"] for x in s], default=0) + 1

    s.append({
        "id": i,
        "movie_id": mi,
        "hall_id": hi,
        "date": date,
        "time": time
    })
    print(f"Ок (ID: {i})")


def show_sessions(s, m, h):
    if not s:
        print("Нет сеансов")
        return

    for x in s:
        movie = next((y for y in m if y["id"] == x["movie_id"]), None)
        hall = next((y for y in h if y["id"] == x["hall_id"]), None)

        mn = movie["title"] if movie else "Неизвестно"
        hn = hall["name"] if hall else "Неизвестно"

        print(f"{x['id']} | {mn} | {hn} | {x['date']} {x['time']}")
