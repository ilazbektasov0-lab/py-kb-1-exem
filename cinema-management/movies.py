def add_movie(m):
    t = input("Название: ").strip()
    if not t:
        print("Пусто")
        return

    g = input("Жанр: ").strip()
    try:
        d = int(input("Минуты: "))
        if d <= 0:
            print("Нужно > 0")
            return
    except ValueError:
        print("Нужно число")
        return

    if m:
        i = max(x["id"] for x in m) + 1
    else:
        i = 1
    m.append({"id": i, "title": t, "genre": g, "duration": d})
    print(f"Ок (ID: {i})")


def show_movies(m):
    if not m:
        print("Нет фильмов")
        return
    for x in m:
        print(f"{x['id']} | {x['title']} | {x['genre']} | {x['duration']}м")


def delete_movie(m):
    show_movies(m)
    if not m:
        return
    try:
        i = int(input("ID: "))
    except ValueError:
        print("Нужно число")
        return

    for x in m:
        if x["id"] == i:
            m.remove(x)
            print("Удалено")
            return
    print("Не найдено")
