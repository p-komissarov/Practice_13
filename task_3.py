def final_price(cost, has_card, is_holiday) -> float:

    cost = float(cost.strip())

    if cost > 30000:
        tier = 10
    elif cost > 20000:
        tier = 7
    elif cost > 15000:
        tier = 5
    elif cost > 5000:
        tier = 3
    else:
        tier = 0

    card = 5 if has_card else 0
    holiday = 3 if is_holiday else 0

    total_discount = min(tier + card + holiday, 15)
    multiplier = (100 - total_discount) / 100
    final = cost * multiplier 

    return(round(final, 2))

cost = input("Введите стоимость товара: ")

has_card = input("Есть ли у Вас дисконтная карта?: ").strip().lower()
if has_card == "да":
    has_card = True
else:
    has_card = False

is_holiday = input("Сегодня праздник?: ").strip().lower()
if is_holiday == "да":
    is_holiday = True
else:
    is_holiday = False

print(final_price(cost, has_card, is_holiday))