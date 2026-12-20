import random
first_number = random.randint(1, 100)
second_number = random.randint(1, 100)
third_number = random.randint(1, 100)
fourth_number = random.randint(1, 100)
fifth_number = random.randint(1, 100)
numbers_list = [first_number, second_number, third_number, fourth_number, fifth_number]
numbers_list[0], min(numbers_list) = min(numbers_list), numbers_list[0]
