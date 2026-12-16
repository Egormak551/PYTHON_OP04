tries = 0
for number_a in range(1,150):
    for number_b in range(1, 150):
        for number_c in range(1, 150):
            for number_d in range(1, 150):
                for number_e in range(1,150):
                    a_stepen = number_a ** 5
                    b_stepen = number_b ** 5
                    c_stepen = number_c ** 5
                    d_stepen = number_d ** 5
                    e_stepen = number_e ** 5
                    total_sum = a_stepen+b_stepen+c_stepen+d_stepen
                    tries += 1
                    if tries %1000000 == 0:
                        print(tries)
                    if total_sum == e_stepen:
                        print(f"{number_a},{number_b},{number_c},{number_d}={number_e}")