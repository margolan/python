age = 10
is_vip = False

while age < 18 and not is_vip:
    print(age)
    is_vip = True if input("VIP? ").strip().lower() == 'yes' else False
    age += 1
    print(is_vip)
