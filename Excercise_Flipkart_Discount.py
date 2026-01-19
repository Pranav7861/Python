#Enter product price
product_price = int(input("Enter product price: "))
#Enter payment mode
Payment_mode = str(input("Enter mode of Payment: "))

#Conditional Statement

if Payment_mode == "Google Pay":
    Discount = 0.2 * product_price
    Final_Price = product_price - Discount
else:
    Discount = 0.1 * product_price
    Final_Price = product_price - Discount

#Displaying the final price to be paid



print(Final_Price)