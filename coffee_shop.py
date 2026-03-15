print("Welcome to ADAM CAFE")
print("     MENU:")
print(" 1:Latte Hot/Ice\t5000/6000\n 2:Espresso\t6000\n 3:Americano\t7000\n")


type = input("How many types of coffee do you want?(1 , 2 or 3)\n")

#1111

if type == "1" or type == "2" or type == "3":
    item1 = input("Enter your first type of coffee:\n")
    if item1 == "Latte":
        h_or_c = input("Hot or Cold:")
        
        if h_or_c == "Hot":       
           price1 = 5000
         
        else: price1 = 6000
    elif item1 == "Espresso":
        price1 = 6000
    elif item1 == "Americano":
        price1 = 7000
    else: price1 = 0
quantity1 = int(input("Enter quantity:")) 
total=quantity1*price1

#222

if type == "2" or type == "3":   
    item2 = (input("Enter your second order:\n"))
    if item2 == "Latte":
        h_or_c = input("Hot or Cold:")
        
        if h_or_c == "Hot":       
           price2 = 5000
         
        else: price2 = 6000
    elif item2 == "Espresso":
        price2 = 6000
    elif item2 == "Americano":
        price2 = 7000
    else: price2 = 0
    quantity2 = int(input("Enter quantity:")) 
    total = total + (quantity2 * price2)

   
#333

if type == "3":   
    item3 = (input("Enter your third order:\n"))
    if item3 == "Latte":
        h_or_c = input("Hot or Cold:")
        
        if h_or_c == "Hot":       
           price3 = 5000
         
        else: price3 = 6000
    elif item3 == "Espresso":
        price3 = 6000
    elif item3 == "Americano":
        price3 = 7000
    else: price3 = 0
    quantity3 = int(input("Enter quantity:")) 
    total = total + (quantity3 * price3)

   
print(f'Your total price is {total} MMK')
print('Thank you for buying coffee at ADAM CAFE!')

