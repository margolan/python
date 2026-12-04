# ================
# Задание 7
# ================

full_name = input("Имя и фамилия: ")
position = input("Должность: ")
phone = input("Телефон: ")
print(
    "С уважением,",
    f"{full_name}",
    f"Должность:\t{position}",
    f"Телефон:\t{phone}",
    sep="\n"
)
