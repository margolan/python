counter = 0

while True:
    request = input("Нажмите Enter (0 - выход): ").strip()

    print(type(request), request)

    if request == "0":
        break

    counter += 1

    print(f"\tНажатий: {counter}")
