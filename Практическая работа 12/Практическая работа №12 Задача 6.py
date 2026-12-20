current_word = input("Введите любое слово (до 16 символов) ")
letters_list = list(current_word)
count_words = len(current_word)
separate_words = count_words/2
if separate_words == 1:
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list[7] = letters_list[1]
    letters_list[1] = ("_")
if separate_words == 2:
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list.append("_")
    letters_list[7] = letters_list[3]
    letters_list[6] = letters_list[2]
    letters_list[2] = ("_")
    letters_list[3] = ("_")
if separate_words == 3:
    letters_list.append("_")
    letters_list.append("_")
    letters_list[7] = letters_list[5]
    letters_list[6] = letters_list[4]
    letters_list[5] = letters_list[3]
    letters_list[3] = ("_")    
    letters_list[4] = ("_")
if count_words > 16:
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