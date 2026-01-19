#Enter the unit
Distance_Measuring_Unit = input("What is the unit of Measurement? If in Kilometers then type K, If in Miles then type M:")

#Enter distance travelled
if Distance_Measuring_Unit.upper() not in ("K", "M"):
    print("You have entered an invalid option")
    exit()
#else:

Distance = float(input("What is the Distance travelled?: "))


#Converter
#if Distance_Measuring_Unit == "K":
#Distance_in_miles = float (Distance / 1.6)
#elif Distance_Measuring_Unit == "M":
#Distance_in_kms = float(Distance * 1.6)

if Distance_Measuring_Unit.upper() == "K":
    print(str(float (Distance / 1.6)) + " miles")
elif Distance_Measuring_Unit.upper() == "M":
    print(str(float(Distance * 1.6)) + " Kms")


