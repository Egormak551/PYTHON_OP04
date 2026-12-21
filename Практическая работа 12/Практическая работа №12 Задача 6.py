current_word = input("Введите любое слово (до 18 символов) ")
lower_current_word = current_word.lower()
letters_list = list(lower_current_word)
count_words = len(lower_current_word)
separate_words = count_words/2
#Предотвращение ошибок, из-за отсутсвия айди элементов массива, из-за того что массив, слишком маленький
if separate_words == 1:
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list[9] = letters_list[1]
    letters_list[1] = ("_")
if separate_words == 2:
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list[9] = letters_list[5]
    letters_list[8] = letters_list[4]
    letters_list[4] = ("_")
    letters_list[5] = ("_")
if separate_words == 3:
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list[9] = letters_list[7]
    letters_list[8] = letters_list[6]
    letters_list[7] = letters_list[5]
    letters_list[5] = ("_")
    letters_list[6] = ("_")
if separate_words == 4:
    letters_list.append("_")
    letters_list.append("_")
    letters_list[9] = letters_list[7]
    letters_list[8] = letters_list[6]
    letters_list[7] = letters_list[5]
    letters_list[6] = letters_list[4]
    letters_list[4] = ("_")
    letters_list[5] = ("_")
    
if count_words > 18:
    print("Слово слишком длинное")
else:
    print(letters_list)
    if letters_list[0] == letters_list[-1]:
        if letters_list[1] == letters_list[-2]:
            if letters_list[2] == letters_list[-3]:
                if letters_list[3] == letters_list[-4]:
                    if letters_list[4] == letters_list[-5]:
                        if letters_list[5] == letters_list[-6]:
                            if letters_list[6] == letters_list[-7]:
                                if letters_list[7] == letters_list[-8]:
                                    if letters_list[8] == letters_list[-9]:
                                        print("Слово является палиндромом")
                                    else:
                                        print("Слово не является палиндромом")
                                else:
                                    print("Слово не является палиндромом")
                            else:
                                print("Слово не является палиндромом")
                        else:
                            print("Слово не является палиндромом")
                    else:
                        print("Слово не является палиндромом")
                else:
                    print("Слово не является палиндромом")
            else:
                print("Слово не является палиндромом")
        else:
            print("Слово не является палиндромом")
    else:
        print("Слово не является палиндромом")
