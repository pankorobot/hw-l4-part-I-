# Найти наибольшее и наименьшее значение в списке
# Найти среднее арифметическое из списка чисел
# Найти второе по величине значение в списке ( [10, 2, 5, 8, 0] -> результат 8)
# Проверить является ли список уже отсортированным.
# Заданы два числа, вывести все нечетные значения между ними
# Заданы два числа, найти сумму всех значений между ними
# Заданы два числа, вывести все числа между ними в обратном порядке (10, 6 -> [10, 9, 8, 7, 6])
# Используя цикл for, range и свойства списков найти заданное число Фибоначчию Фибоначчи — это последовательность, где каждое новое число = сумма двух предыдущих. 0,1,1,2,3,5,8,13,21,34….

# numbers = [10, 2, 5, 8, 0]
# max_value = max(numbers)
# min_value = min(numbers)
# print(f"Найбольшее значение в списке: {max_value}, а наименьшее: {min_value}")

# average = sum(numbers) / len(numbers)
# print(f"Среднее арифметическое: {average}")

# num_sorted = sorted(set(numbers), reverse=True)
# second_max_sorted = num_sorted[1] if len(num_sorted) >= 2 else None
# print(f"Второе по величине: {second_max_sorted}")

# def is_sorted(n):
#     return n == sorted(n)
# numbers = [10, 2, 5, 8, 0]
# print(f"Отсортирован: {is_sorted(numbers)}")

# a, b = 3, 10
# odd_numbers = [x for x in range(a, b+1) if x % 2 != 0]
# print(odd_numbers)

# total = sum(range(a, b+1))
# print(f"Сумма: {total}")

# a1, b1 = 10, 6
# result = sorted(range(b1, a1+1), reverse=True) # 1 вариант
# result = list(range(a1, b1-1, -1)) # 2 вариант
# print(result)

# def fibonacci(n):
#     if n <= 0:
#         return 0
#     elif n == 1:
#         return 1
#     a, b = 0, 1
#     for _ in range(2, n+1):
#         a, b = b, a + b
#     return b
# n = 9
# print(f"F{9} = {fibonacci(9)}")