# ================
# Задание 1
# ================

word = input('Скажите любое слово')
print('\n', word, word, word)


# ================
# Задание 2
# ================

movie_name = input('Название фильма: ')
print(movie_name)
movie_year = input('Год выхода: ')
print(movie_year)
movie_genre = input('Жанр: ')
print(movie_genre)

print(f"Фильмы «{movie_name}» ({movie_year}), жанр: {movie_genre}")


# ================
# Задание 3
# ================

auto_brand = input()
auto_model = input()
auto_color = input()

print(f"Автомобиль {auto_brand} {auto_model}, цвет - {auto_color}")
print(auto_brand, auto_model, auto_color, sep=" | ")


# ================
# Задание 4
# ================

weather = input()
print("Утром: ", weather)

weather = input()
print("Днем: ", weather)

weather = input()
print("Вечером: ", weather)


# ================
# Задание 5
# ================

day = input('День: ')
print(day)
month = input("Месяц: ")
print(month)
year = input("Год: ")
print(year)

print("Дата рождения: ", end="")
print(day, month, year, sep=".")


