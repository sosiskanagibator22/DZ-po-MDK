print("Что надеть сегодня?")

temperature = input("Температура между 20 и 30 градусами? (yes/no) ")

if temperature.lower() == 'yes':
    is_rainy = input("Есть ли дождь? (yes/no) ")
    if is_rainy.lower() == 'yes':
        print("Футболка, шорты и дождевик подойдут.")
    else:
        print("Можно надеть футболку и шорты.")
else:
    temperature = input("Температура выше 0 градусов? (yes/no) ")
    if temperature.lower() == 'no':
        print("Лучше взять пуховик.")
    else:
        is_rainy = input("Есть ли дождь? (yes/no) ")
        if is_rainy.lower() == 'no':
            print("Подойдет пальто.")
        else:
            is_raining_heavily = input("Дождь сильный? (yes/no) ")
            if is_raining_heavily.lower() == 'yes':
                print("Надень пальто, возьми резиновые сапоги и зонт.")
            else:
                print("Пальто и дождевик справятся.")
