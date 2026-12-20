bull = 10
cow = 5
calf = 0.5
combinations = 0
for bull_count in range(1,11):
    for cow_count in range(1,20):
        for calf_count in range(1,200):
            total_cost = (bull*bull_count)+(cow*cow_count)+(calf*calf_count)
            if total_cost == 100:
                print("Комбинация покупки на 100 рублей")
                print(f"{bull_count},{cow_count},{calf_count}")
                combinations += 1
print(f"Всего варциаций покупок = {combinations}")