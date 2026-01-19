Marks = int(input("Enter Marks: "))

if Marks > 35:
    print("Congragulations. You have Passed."
          " Collect your marks card."
          " Jai Sri Ram.")
else:
    print("Sorry. You have Failed")

#Variation 2

if Marks := 35: #This will throw error as single = operator is used for assignment of value to a variable
    print("Congragulations. You have Passed.")


#Variation 3

if Marks == 35: #This is the correct method for equal operator
    print("Congragulations. You have just passed.")

#Variation 4

if Marks >= 35:
    print("Congragulations. You have just passed.")

#Variation 5

if Marks < 35:
    print("You have Failed")

#Variation 6

if Marks != 35:
    print("You have either failed or passed.")