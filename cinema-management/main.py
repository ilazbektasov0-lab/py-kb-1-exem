from movies import add_movie, show_movies, delete_movie
from halls import add_hall, show_halls
from sessions import add_session, show_sessions
from booking import add_booking, show_bookings, cancel_booking


def main():
    m = []
    h = []
    s = []
    b = []

    while range(1):
        print("\n1. +фильм  2. Фильмы  3. -фильм")
        print("4. +зал    5. Залы")
        print("6. +сеанс  7. Сеансы")
        print("8. +бронь  9. Брони   10. -бронь")
        print("0. Выход")

        c = input("> ").strip()

        if c == "1":
            add_movie(m)
        elif c == "2":
            show_movies(m)
        elif c == "3":
            delete_movie(m)
        elif c == "4":
            add_hall(h)
        elif c == "5":
            show_halls(h)
        elif c == "6":
            add_session(s, m, h)
        elif c == "7":
            show_sessions(s, m, h)
        elif c == "8":
            add_booking(b, s, h)
        elif c == "9":
            show_bookings(b, s)
        elif c == "10":
            cancel_booking(b)
        elif c == "0":
            break
        else:
            print("Неверно")


if __name__ == "__main__":
    main()
