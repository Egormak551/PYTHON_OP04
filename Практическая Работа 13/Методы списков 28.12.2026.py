from math import trunc

tag_flag = False
numbers_list = [10,5,17,3,8]
numbers_list.insert(0, 2)
numbers_list.insert(1, 6)
numbers_list.insert(2, 14)
numbers_list.insert(4, 4)
numbers_list.insert(5, 11)
numbers_list.insert(6, 16)
numbers_list.insert(7, 12)
numbers_list.insert(9,4)
numbers_list.remove(17)
numbers_list.insert(10, 16)
numbers_list.insert(11, 1)
numbers_list.insert(12,0)
numbers_list.remove(3)
numbers_list.insert(2, 3)
numbers_list.extend([16,10,10,8,5,1,11,10,10,12,0,0,6,14,8,2,12,14,5,6,12,1,2,10,14,9,1,15,1,2,14,16,6,7,5])
print(numbers_list)

print(len(numbers_list))
print(numbers_list[-1])
numbers_list.reverse()
print(numbers_list)
for curent_number in range (0,49):
    if numbers_list[curent_number] == 5 or numbers_list[curent_number] == 17:
        tag_flag = True
if tag_flag == True:
    print("YES")
else:
    print("NO")