#8.Check if a value exists in a list

numbers_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
value = int(input("Enter a number to look for in the list: "))

found = False

for i in numbers_list:
    if i == value:
        found = True
        break

if found:
    print("Value found in the list")
else:
    print("Value not found in the list")
