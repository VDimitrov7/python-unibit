import math


class ScientificCalculator:
    def __init__(self):
        self.history = []

    def add(self, a, b):
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    def multiply(self, a, b):
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result

    def divide(self, a, b):
        if b == 0:
            return "Грешка: деление на 0!"

        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result

    def power(self, a, b):
        result = a ** b
        self.history.append(f"{a} ^ {b} = {result}")
        return result

    def square_root(self, a):
        if a < 0:
            return "Грешка: не може корен от отрицателно число!"

        result = math.sqrt(a)
        self.history.append(f"√{a} = {result}")
        return result

    def sin(self, a):
        result = math.sin(math.radians(a))
        self.history.append(f"sin({a}) = {result}")
        return result

    def cos(self, a):
        result = math.cos(math.radians(a))
        self.history.append(f"cos({a}) = {result}")
        return result

    def tan(self, a):
        result = math.tan(math.radians(a))
        self.history.append(f"tan({a}) = {result}")
        return result

    def logarithm(self, a):
        if a <= 0:
            return "Грешка: логаритъмът трябва да е от положително число!"

        result = math.log10(a)
        self.history.append(f"log({a}) = {result}")
        return result

    def decimal_to_binary(self, number):
        result = bin(number)[2:]
        self.history.append(f"{number} от десетична в двоична = {result}")
        return result

    def decimal_to_hexadecimal(self, number):
        result = hex(number)[2:].upper()
        self.history.append(f"{number} от десетична в шестнадесетична = {result}")
        return result

    def decimal_to_octal(self, number):
        result = oct(number)[2:]
        self.history.append(f"{number} от десетична в осмична = {result}")
        return result

    def binary_to_decimal(self, number):
        try:
            result = int(number, 2)
            self.history.append(f"{number} от двоична в десетична = {result}")
            return result
        except ValueError:
            return "Грешка: въведеното число не е валидно двоично число!"

    def hexadecimal_to_decimal(self, number):
        try:
            result = int(number, 16)
            self.history.append(f"{number} от шестнадесетична в десетична = {result}")
            return result
        except ValueError:
            return "Грешка: въведеното число не е валидно шестнадесетично число!"

    def octal_to_decimal(self, number):
        try:
            result = int(number, 8)
            self.history.append(f"{number} от осмична в десетична = {result}")
            return result
        except ValueError:
            return "Грешка: въведеното число не е валидно осмично число!"

    def show_history(self):
        return self.history

    def clear_history(self):
        self.history.clear()
        return "Историята е изчистена."