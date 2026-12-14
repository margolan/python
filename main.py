print("=== РЕГИСТРАЦИЯ ===")

first_name = input("Имя: ").strip().capitalize()
last_name = input("Фамилия: ").strip().capitalize()

print(f"Полное имя: {last_name} {first_name}")
print(f"Кратко: {last_name} {first_name[0]}.")
print(f"Логин: {last_name.lower()}_{first_name[0].lower()}")

print("*" * 15)
print(f"Добро пожаловать, {first_name}!")
print("*" * 15)
