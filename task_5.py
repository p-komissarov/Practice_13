def cellular_price(card_price) -> int:

    card_price = int(card_price.strip())

    if card_price == 5 or card_price == 10:
        equivalent = card_price
    elif card_price == 25:
        equivalent = card_price + 3
    elif card_price == 50:
        equivalent = card_price + 8
    elif card_price == 100:
        equivalent = card_price + 20
    else:
        return

    return(equivalent)

card_price = input("Введите стоимость карты: ")
print(cellular_price(card_price))