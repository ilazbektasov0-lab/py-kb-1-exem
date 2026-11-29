movies = [
    {"id": 1, "title": "Avatar", "genre": "Fantasy"},
    {"id": 2, "title": "Titanic", "genre": "Drama"},
    {"id": 3, "title": "Spider-Man", "genre": "Action"}
]


def show_movies():
    for movie in movies:
        print(movie["title"], "-", movie["genre"])
