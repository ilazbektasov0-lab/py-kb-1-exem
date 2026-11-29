halls = [
    {"id": 1, "name": "Hall 1", "seats": 50},
    {"id": 2, "name": "Hall 2", "seats": 100},
    {"id": 3, "name": "Hall 3", "seats": 75}
]


def show_halls():
    for hall in halls:
        print(hall["name"], "-", hall["seats"], "seats")
