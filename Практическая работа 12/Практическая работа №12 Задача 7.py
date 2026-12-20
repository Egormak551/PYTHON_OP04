numbers_list = [10, 20, 30, 40, 50]
current_number = int(input("Введите число из массива:"))
for current_list_number in range(0, len(numbers_list)):
    if current_number == numbers_list[current_list_number]:
        print("Число найдено, номер числа в массиве: ", current_list_number+1)
        break
else:
    print("Нет такого числа")