current_number = int(input("Введите любое натуральное число, больше 1 - "))
uneven_number_list = [current_number]
while current_number !=0 :
    current_number -=1
    if current_number %2 != 0:
        uneven_number_list.append(current_number)
print (uneven_number_list)
