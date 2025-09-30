from db import init_db
from services import register, login, check_balance, deposit, withdraw, change_pin, toggle_sms
from utils import input_card_data
from models import Card


def main():
    init_db()

    while True:
        print("1. Login")
        print("2. Register")
        print("3. Chiqish")
        choice = input("Tanlang: ")

        if choice == "1":
            seria = input("Karta raqami: ")
            pin = input("PIN-kod: ")
            user = login(seria, pin)
            if user:
                print(f"Xush kelibsiz, {user[4]}!")
                user_menu(user)
            else:
                print("Karta yoki PIN noto‘g‘ri.")

        elif choice == "2":
            seria, pin, phone, owner, balance = input_card_data()
            card = Card(seria, pin, phone, owner, balance)
            register(card)

        elif choice == "3":
            print("Dasturdan chiqildi.")
            break
        else:
            print("Noto‘g‘ri tanlov!")


def user_menu(user):
    seria = user[1]
    while True:
        print("1) Balansni ko'rish")
        print("2) Pul qo'yish")
        print("3) Pul yechish")
        print("4) PINni almashtirish")
        print("5) SMS xizmatini yoqish/o'chirish")
        print("0) Chiqish")

        choice = input("Tanlang: ")

        if choice == "1":
            balance = check_balance(seria)
            print(f"Balans: {balance} so'm")

        elif choice == "2":
            amount = float(input("Necha so'm qo'yasiz: "))
            deposit(seria, amount)
            print("Pul qo‘yildi.")

        elif choice == "3":
            amount = float(input("Necha so'm yechasiz: "))
            if withdraw(seria, amount):
                print("Pul berildi.")
            else:
                print("Balans yetarli emas.")

        elif choice == "4":
            new_pin = input("Yangi PIN (4 raqam): ")
            change_pin(seria, new_pin)
            print("PIN muvaffaqiyatli o‘zgartirildi.")

        elif choice == "5":
            status = toggle_sms(seria)
            if status:
                print("SMS xizmati yoqildi.")
            else:
                print("SMS xizmati o‘chirildi.")

        elif choice == "0":
            print("Chiqildi.")
            break
        else:
            print("Noto‘g‘ri tanlov!")


if __name__ == "__main__":
    main()
