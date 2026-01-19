#7. Find largest number in a list

numbers_list = [100, 2, 3, 4, 5, 6, 7, 8, 9, 10]
largest = numbers_list[0]

for i in numbers_list:
    if i > largest:
        largest = i

print(largest)