def make_payment(p):

    p = float(p.strip())
    
    if p > 1000 or p < 20:
        print("Повторить попытку")
    else:
        print("Успех")

p = input("Введите сумму платежа: ")
make_payment(p)