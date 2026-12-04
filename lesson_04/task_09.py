# ================
# Задание 9
# ================

origin = input("Откуда едем? ")
destination = input("Куда едем? ")
at_time = input("Во сколько? ")
rate = input("Какой тариф? ")

print(
    f"Откуда:\t{origin}",
    f"Куда:\t{destination}",
    f"Время:\t{at_time}",
    f"Тариф:\t{rate}",
    f"Маршрут: {origin} → {destination}, {at_time}",
    sep="\n",
)
