# Варіант 4
RED = "\033[31m"
RESET = "\033[0m"

# Масив 16 цілих чисел, впорядкованих по не спаданню
arr = [2, 3, 6, 9, 11, 12, 12, 12, 14, 20, 26, 26, 33, 34, 38, 41]

# Виводимо масив
print(f"Масив {RED}16{RESET} елементів:")
print(RED + " ".join(map(str, arr)) + RESET)

# Перевірка чи масив впорядкований по не спаданню
is_sorted = all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))
if not is_sorted:
    print(f"{RED}Помилка: масив не впорядкований по не спаданню!{RESET}")
else:
    x = int(input("Введіть ціле число: "))

    found = False
    for i in range(len(arr) - 1):
        if arr[i] <= x <= arr[i + 1]:
            print(f"Номер елемента: {i + 1}")
            print(f"{arr[i]}<= {x} <= {arr[i + 1]}")
            found = True
            break

    if not found:
        print(f"Елемент {x} не знаходиться між жодними сусідніми елементами масиву.")