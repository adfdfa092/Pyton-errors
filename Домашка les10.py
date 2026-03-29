def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Помилка, введіть число")
def calculator():
    print("\n--- Калькулятор ---")
    print("1: +, 2: -, 3: *, 4: /")
    
    try:
        choice = input("Оберіть дію: ")
        if choice not in ['1', '2', '3', '4']:
            raise ValueError("Невірний вибір операції")

        num1 = get_number("Перше число: ")
        num2 = get_number("Друге число: ")

        if choice == '1': print(f"Результат: {num1 + num2}")
        elif choice == '2': print(f"Результат: {num1 - num2}")
        elif choice == '3': print(f"Результат: {num1 * num2}")
        elif choice == '4':
            try:
                print(f"Результат: {num1 / num2}")
            except ZeroDivisionError:
                print("Ділення на нуль неможливе")
    except ValueError as e:
        print(f"Помилка введення: {e}")
def user_info():
    name = input("\nВведіть ваше ім'я: ")
    while True:
        try:
            age = int(input("Введіть ваш вік (1-110): "))
            if not 1 <= age <= 110:
                raise ValueError("Вік має бути в межах від 1 до 110.")
            print(f"Привіт, {name}! Ваш вік {age}")
            break
        except ValueError as e:
            print(f"Помилка: {e}. Спробуйте ще раз")
def list_access():
    numbers = [10, 20, 30, 40, 50]
    print(f"\nЄ список з {len(numbers)} елементів.")
    try:
        index = int(input("Введіть індекс (0-4): "))
        print(f"Елемент за індексом {index}: {numbers[index]}")
    except IndexError:
        print("Такого індексу не існує.")
    except ValueError:
        print("Індекс має бути цілим числом.")
def read_file_safe():
    filename = "data.txt"
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
            print(f"\nЗміст файлу:\n{content}")
    except FileNotFoundError:
        print(f"\n Файл '{filename}' не знайдено, але програма працює")
def currency_converter():
    USD_TO_UAH = 43.69
    print("\nКонвертер USD -> UAH")
    try:
        usd = float(input("Введіть суму в USD: "))
        if usd < 0:
            raise ValueError("Сума не може бути від'ємною")
        print(f"Це буде {usd * USD_TO_UAH} UAH")
    except ValueError as e:
        print(f"Помилка конвертації {e}")
def event_registration():
    print("\nРеєстрація на IT-конференцію")
    db = {"admin": "pass123", "user1": "qwerty"}

    try:
        username = input("Введіть нікнейм: ")
        print(f"Статус пароля: {db[username]}") 
    except KeyError:
        print("Користувача не знайдено в системі.")

    try:
        input("Натисніть Enter, щоб підтвердити участь")
    except KeyboardInterrupt:
        print("\nРеєстрацію перервано користувачем.")
        return
    try:
        tickets = input("Скільки квитків бронюємо? ")
        total = int(tickets) * 500 
        print(f"Загальна вартість: {total} грн")
    except ValueError:
        print("Помилка: Кількість квитків має бути числом.")

if __name__ == "__main__":
    calculator()
    user_info()
    list_access()
    read_file_safe()
    currency_converter()
    event_registration()