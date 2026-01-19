#6. Count even and odd numbers in a list

numbers_list = [1,2,3,4,5,6,7,8,9,10]

even=0
odd=0

for number in numbers_list:
    if number % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print(even)
print(odd)