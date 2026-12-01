def add_session(sessions, movies, halls):
    if len(movies) == 0:
        print("Сначала добавь фильм")
        return

    if len(halls) == 0:
        print("Сначала добавь кинозал")
        return

    print("Список фильмов:")

    for movie in movies:
        print(movie["id"], movie["name"])

    movie_id = int(input("Введи ID фильма: "))

    movie_found = False

    for movie in movies:
        if movie["id"] == movie_id:
            movie_found = True

    if movie_found == False:
        print("Такого фильма нет")
        return

    print("Список кинозалов:")

    for hall in halls:
        print(hall["id"], hall["name"])

    hall_id = int(input("Введи ID кинозала: "))

    hall_found = False

    for hall in halls:
        if hall["id"] == hall_id:
            hall_found = True

    if hall_found == False:
        print("Такого кинозала нет")
        return

    date = input("Введи дату: ")
    time = input("Введи время: ")

    session_id = len(sessions) + 1

    session = {
        "id": session_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    }

    sessions.append(session)

    print("сеанс добавлен")
