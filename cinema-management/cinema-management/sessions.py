sessions = [
    {"id": 1, "movie": "Avatar", "hall": 1, "time": "12:00"},
    {"id": 2, "movie": "Titanic", "hall": 2, "time": "15:00"},
    {"id": 3, "movie": "Spider-Man", "hall": 3, "time": "18:00"}
]


def show_sessions():
    for session in sessions:
        print(
            session["movie"],
            "-", session["time"],
            "- Hall", session["hall"]
        )
