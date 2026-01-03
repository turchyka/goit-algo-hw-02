from queue import Queue
from collections import deque
import time



# ЗАВДАННЯ 1

# Створити чергу заявок
queue = Queue()

# Лічильник для унікальних заявок
request_id = 1


# Функція generate_request()
def generate_request():
    global request_id

    # Створити нову заявку
    request = f"Заявка №{request_id}"

    # Додати заявку до черги
    queue.put(request)

    print(f"Створено {request}")
    request_id += 1


# Функція process_request()
def process_request():
    # Якщо черга не пуста
    if not queue.empty():
        # Видалити заявку з черги
        request = queue.get()

        # Обробити заявку
        print(f"Обробляється {request}")
        time.sleep(1)
        print(f"{request} оброблено")
    else:
        # Інакше вивести повідомлення
        print("Черга пуста")



# ЗАВДАННЯ 2

# Функція перевірки паліндрома
def is_palindrome(text):
    # Створити двосторонню чергу
    d = deque()

    # Прибрати пробіли та змінити регістр
    text = text.replace(" ", "").lower()

    # Додати всі символи рядка до deque
    for char in text:
        d.append(char)

    # Порівнювати символи з обох кінців
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False

    return True



while True:
    print("\nОберіть дію:")
    print("1 — Створити нову заявку")
    print("2 — Обробити заявку")
    print("3 — Перевірити рядок на паліндром")
    print("0 — Вийти")

    choice = input("Ваш вибір: ")

    # Поки користувач не вийде з програми
    if choice == "1":
        generate_request()

    elif choice == "2":
        process_request()

    elif choice == "3":
        text = input("Введіть рядок: ")
        if is_palindrome(text):
            print("Рядок є паліндромом")
        else:
            print("Рядок НЕ є паліндромом")

    elif choice == "0":
        print("Програму завершено")
        break

    else:
        print("Невірний вибір")
