def input_card_data():
    seria = input("Karta raqami (16 ta raqam): ")
    pin_code = input("PIN-kod (4 ta raqam): ")
    phone = input("Telefon raqam (+998...): ")
    owner = input("F.I.Sh: ")
    balance = float(input("Boshlang‘ich balans: "))
    return seria, pin_code, phone, owner, balance
