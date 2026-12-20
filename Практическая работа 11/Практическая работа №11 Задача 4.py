number_zero = 0
number_one = 0
number_two = 0
number_three = 0
number_four = 0
number_five = 0
number_last = 0
even_number = 0
number_sum = 0
number_multiply = 1

current_number = input("Введите любое натуральное число - ")
current_number_list = list(current_number)
print(current_number_list)
# Кол-во повторений числа один
for current_number in range(0, len(current_number_list)):
    if current_number_list[current_number] == "1":
        number_one += 1
# Кол-во повторений числа два
for current_number in range(0, len(current_number_list)):
    if current_number_list[current_number] == "2":
        number_two += 1
# Кол-во повторений числа три
for current_number in range(0, len(current_number_list)):
    if current_number_list[current_number] == "3":
        number_three += 1
# Кол-во повторений числа четыре
for current_number in range(0, len(current_number_list)):
    if current_number_list[current_number] == "4":
        number_four += 1
# Кол-во повторений числа пять
for current_number in range(0, len(current_number_list)):
    if current_number_list[current_number] == "5":
        number_five += 1
# Кол-во повторений последнего числа
for current_number in range(0, len(current_number_list)):
    number_last_count = current_number_list[-1]
    if current_number_list[current_number] == number_last_count:
        number_last += 1    
# Кол-во чётных чисел
for current_number in range(0, len(current_number_list)):
    if int(current_number_list[current_number]) %2 == 0:
        even_number += 1
#Сложение чисел больше пяти
for current_number in range(0, len(current_number_list)):
    if int(current_number_list[current_number]) > 5:
        number_sum += int(current_number_list[current_number])
#Умножение чисел больше семи      
for current_number in range(0, len(current_number_list)):
    if int(current_number_list[current_number]) > 7:
        number_multiply *= int(current_number_list[current_number])

print ("Кол-во повторений цифер в числе - ",current_number) 
print ("Цифра один повторяется - ",number_one)
print ("Цифра два повторяется - ",number_two)
print ("Цифра три повторяется - ",number_three)
print ("Цифра четыре повторяется - ",number_four)
print ("Цифра пять повторяется - ",number_five)
print ("Последняя цифра повторяется - ",number_last)
print ("Чётных цифр - ",even_number)
print ("Сумма цифр больше пяти - ",number_sum)
print ("Произведение цифр больше семи - ",number_multiply)