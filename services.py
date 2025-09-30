from db import get_connection
from models import Card


def register(card: Card):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO accounts (seria, pin_code, phone_number, owner, balance)
            VALUES (%s, %s, %s, %s, %s)
        """, (card.seria, card.pin_code, card.phone_number, card.owner, card.balance))
        conn.commit()
        print("Hisob muvaffaqiyatli yaratildi!")
    except Exception as e:
        print("Xatolik:", e)
    finally:
        conn.close()


def login(seria, pin_code):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM accounts WHERE seria=%s AND pin_code=%s", (seria, pin_code))
    user = cur.fetchone()
    conn.close()
    return user


def check_balance(seria):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT balance FROM accounts WHERE seria=%s", (seria,))
    balance = cur.fetchone()[0]
    conn.close()
    return balance


def deposit(seria, amount):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE accounts SET balance = balance + %s WHERE seria=%s", (amount, seria))
    conn.commit()
    conn.close()


def withdraw(seria, amount):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT balance FROM accounts WHERE seria=%s", (seria,))
    balance = cur.fetchone()[0]
    if balance >= amount:
        cur.execute("UPDATE accounts SET balance = balance - %s WHERE seria=%s", (amount, seria))
        conn.commit()
        conn.close()
        return True
    else:
        conn.close()
        return False


def change_pin(seria, new_pin):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE accounts SET pin_code=%s WHERE seria=%s", (new_pin, seria))
    conn.commit()
    conn.close()


def toggle_sms(seria):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("ALTER TABLE accounts ADD COLUMN IF NOT EXISTS sms_enabled BOOLEAN DEFAULT FALSE;")
    cur.execute("SELECT sms_enabled FROM accounts WHERE seria=%s", (seria,))
    status = cur.fetchone()[0]
    new_status = not status
    cur.execute("UPDATE accounts SET sms_enabled=%s WHERE seria=%s", (new_status, seria))
    conn.commit()
    conn.close()
    return new_status
