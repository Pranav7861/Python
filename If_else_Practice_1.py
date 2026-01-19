#Enter name
Name = input("Enter your name: ")

#Length validation
if len(Name) < 3:
    print("Your name is too short")
elif len(Name) > 60:
    print("Your name is too long")
else: print("Your name is valid")