def add_booking(b, s, h):
    if not s:
        print("Нет сеансов")
        return

    for x in s:
        print(f"Сеанс {x['id']}: {x['date']} {x['time']} (зал {x['hall_id']})")

    try:
        si = int(input("ID сеанса: "))
    except ValueError:
        print("Нужно число")
        return

    se = next((x for x in s if x["id"] == si), None)
    if not se:
        print("Нет сеанса")
        return

    ha = next((x for x in h if x["id"] == se["hall_id"]), None)
    if not ha:
        print("Нет зала")
        return

    n = input("Имя: ").strip()
    if not n:
        print("Пусто")
        return

    try:
        r = int(input(f"Ряд (1-{ha['rows']}): "))
        c = int(input(f"Место (1-{ha['seats_per_row']}): "))
    except ValueError:
        print("Нужно число")
        return

    if not (1 <= r <= ha["rows"] and 1 <= c <= ha["seats_per_row"]):
        print("Нет места")
        return

    for x in b:
        if x["session_id"] == si and x["row"] == r and x["seat"] == c:
            print("Занято")
            return

    i = max([x["id"] for x in b], default=0) + 1
    b.append({
        "id": i,
        "session_id": si,
        "customer_name": n,
        "row": r,
        "seat": c
    })
    print(f"Ок (ID: {i})")


def show_bookings(b, s):
    if not b:
        print("Нет броней")
        return

    for x in b:
        se = next((y for y in s if y["id"] == x["session_id"]), None)
        dt = f"{se['date']} {se['time']}" if se else f"сеанс {x['session_id']}"
        print(f"{x['id']} | {dt} | {x['customer_name']} | ряд {x['row']} место {x['seat']}")


def cancel_booking(b):
    if not b:
        print("Нет броней")
        return

    try:
        i = int(input("ID: "))
    except ValueError:
        print("Нужно число")
        return

    for x in b:
        if x["id"] == i:
            b.remove(x)
            print("Отменено")
            return

    print("Не найдено")
