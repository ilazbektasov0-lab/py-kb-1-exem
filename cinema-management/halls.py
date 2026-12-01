def add_hall(h):
    n = input("Название: ").strip()
    if not n:
        print("Пусто")
        return

    try:
        r = int(input("Ряды: "))
        s = int(input("Места: "))
        if r <= 0 or s <= 0:
            print("Нужно > 0")
            return
    except ValueError:
        print("Нужно число")
        return

    i = max([x["id"] for x in h], default=0) + 1
    h.append({
        "id": i,
        "name": n,
        "rows": r,
        "seats_per_row": s
    })
    print(f"Ок (ID: {i})")


def show_halls(h):
    if not h:
        print("Нет залов")
        return

    for x in h:
        c = x["rows"] * x["seats_per_row"]
        print(f"{x['id']} | {x['name']} | {x['rows']}x{x['seats_per_row']} ({c})")
