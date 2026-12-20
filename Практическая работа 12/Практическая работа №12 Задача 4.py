count_marks_five = 0
count_marks_four = 0
marks_list = [5, 4, 3, 5, 2, 5, 4, 3, 5, 5]
for current_mark in range(0,10):
    if marks_list[current_mark] == 5:
        count_marks_five +=1
    elif marks_list[current_mark] == 4:
        count_marks_four +=1
print ("Кол-во пятёрок:", count_marks_five)
print ("Кол-во четвёрок: ", count_marks_four)