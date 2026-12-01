def add_movie(m):
    n = input("Название фильма: ").strip()
    if not n:
        print("Пусто")
        return

    g = input("Жанр: ").strip()
    if not g:
        print("Пусто")
        return

    try:
        d = int(input("Продолжительность (мин): "))
        if d <= 0:
            print("Нужно > 0")
            return
    except ValueError:
        print("Нужно число")
        return

    i = max([x["id"] for x in m], default=0) + 1
    m.append({"id": i, "title": n, "genre": g, "duration": d})
    print(f"Ок (ID: {i})")


def show_movies(m):
    if not m:
        print("Нет фильмов")
        return

    for x in m:
        print(f"{x['id']} | {x['title']} | {x['genre']} | {x['duration']} мин")


def delete_movie(m):
    if not m:
        print("Нет фильмов")
        return

    show_movies(m)

    try:
        i = int(input("ID фильма: "))
    except ValueError:
        print("Нужно число")
        return

    for x in m:
        if x["id"] == i:
            m.remove(x)
            print("Удалено")
            return

    print("Не найдено")
