"""Поиск наибольшего числа в массиве из 10 чисел."""
import random

SIZE = 10

def find_max(numbers):
     """Возвращает наибольший элемент и его индекс (перебор в цикле)."""
     max_value = numbers[0]
     max_index = 0
     for i in range(1, len(numbers)):
         if numbers[i] > max_value:
             max_value = numbers[i]
             max_index = i
     return max_value, max_index

def read_numbers():
     """Читает 10 чисел с клавиатуры или генерирует их случайно."""
     answer = input("Ввести числа вручную? (y/n): ").strip().lower()
     if answer != "y":
         return [random.randint(-100, 100) for _ in range(SIZE)]
     numbers = []
     while len(numbers) < SIZE:
         raw = input(f"Введите число {len(numbers) + 1} из {SIZE}: ")
         try:
             numbers.append(float(raw) if "." in raw else int(raw))
         except ValueError:
             print("Ошибка: нужно ввести число. Попробуйте ещё раз.")
     return numbers

def main():
     numbers = read_numbers()
     print("Массив:", numbers)
     max_value, max_index = find_max(numbers)
     print(f"Наибольшее число: {max_value} (позиция {max_index + 1})")

if __name__ == "__main__":
     main()
