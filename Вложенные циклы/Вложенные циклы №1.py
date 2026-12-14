size_of_desk = 8
count_gorisontal = 0
count_vertical = 0
parity = 0
print("┌────────────────────────┐")
while count_vertical != 8:
    print("|",end="")
    while count_gorisontal != size_of_desk:
        if parity % 2 == 0:
            print("[b]",end="")
            count_gorisontal +=1
            if count_gorisontal != size_of_desk:
                print("[w]",end="")
                count_gorisontal +=1
        if parity % 2 == 1:
            print("[w]", end="")
            count_gorisontal += 1
            if count_gorisontal != size_of_desk:
                print("[b]", end="")
                count_gorisontal += 1
    count_gorisontal = 0
    parity += 1
    count_vertical += 1
    print("|")
print("└────────────────────────┘")