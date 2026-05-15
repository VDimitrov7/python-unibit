from models import ScientificCalculator


calc = ScientificCalculator()


while True:
    print("\n--- НАУЧЕН КАЛКУЛАТОР ---")
    print("1. Събиране")
    print("2. Изваждане")
    print("3. Умножение")
    print("4. Деление")
    print("5. Степенуване")
    print("6. Корен квадратен")
    print("7. Синус")
    print("8. Косинус")
    print("9. Тангенс")
    print("10. Логаритъм")
    print("11. Десетична -> Двоична")
    print("12. Десетична -> Шестнадесетична")
    print("13. Десетична -> Осмична")
    print("14. Двоична -> Десетична")
    print("15. Шестнадесетична -> Десетична")
    print("16. Осмична -> Десетична")
    print("17. История")
    print("18. Изчистване на история")
    print("19. Изход")

    choice = input("Избери опция: ")

    if choice == "19":
        print("Край на програмата.")
        break

    elif choice == "17":
        history = calc.show_history()

        if len(history) == 0:
            print("Историята е празна.")
        else:
            print("\n--- ИСТОРИЯ ---")
            for item in history:
                print(item)

    elif choice == "18":
        print(calc.clear_history())

    elif choice in ["1", "2", "3", "4", "5"]:
        try:
            a = float(input("Въведи първо число: "))
            b = float(input("Въведи второ число: "))

            if choice == "1":
                print("Резултат:", calc.add(a, b))
            elif choice == "2":
                print("Резултат:", calc.subtract(a, b))
            elif choice == "3":
                print("Резултат:", calc.multiply(a, b))
            elif choice == "4":
                print("Резултат:", calc.divide(a, b))
            elif choice == "5":
                print("Резултат:", calc.power(a, b))

        except ValueError:
            print("Грешка: моля въведи валидни числа!")

    elif choice in ["6", "7", "8", "9", "10"]:
        try:
            a = float(input("Въведи число: "))

            if choice == "6":
                print("Резултат:", calc.square_root(a))
            elif choice == "7":
                print("Резултат:", calc.sin(a))
            elif choice == "8":
                print("Резултат:", calc.cos(a))
            elif choice == "9":
                print("Резултат:", calc.tan(a))
            elif choice == "10":
                print("Резултат:", calc.logarithm(a))

        except ValueError:
            print("Грешка: моля въведи валидно число!")

    elif choice in ["11", "12", "13"]:
        try:
            number = int(input("Въведи цяло десетично число: "))

            if choice == "11":
                print("Двоична система:", calc.decimal_to_binary(number))
            elif choice == "12":
                print("Шестнадесетична система:", calc.decimal_to_hexadecimal(number))
            elif choice == "13":
                print("Осмична система:", calc.decimal_to_octal(number))

        except ValueError:
            print("Грешка: моля въведи цяло число!")

    elif choice == "14":
        number = input("Въведи двоично число: ")
        print("Десетична система:", calc.binary_to_decimal(number))

    elif choice == "15":
        number = input("Въведи шестнадесетично число: ")
        print("Десетична система:", calc.hexadecimal_to_decimal(number))

    elif choice == "16":
        number = input("Въведи осмично число: ")
        print("Десетична система:", calc.octal_to_decimal(number))

    else:
        print("Невалиден избор! Опитай отново.")