#Define the menu of restaurant

menu = {
    "Pizza" : 350,
    "Burger" : 200,
    "Dosa Sambar" : 100,
    "Dal Bhatti" : 200,
    "Vegitables Soup" : 60,
    "Vegg Biryani" : 150,
    "Fried Rice" : 130,
}
print("Welcome to our : || Radha Krishna Resturant || ")
print("Pizza : 350\n""Burger : 200\n""Dosa Sambar : 100\n""Dal Bhatti : 200\n""vegitables Soup : 60\n""Vegg Biryani : 150\n""Fried Rice : 130\n")

order__total = 0                                                                                

item__1 = input("Please choose your order sir or madam : ")
if item__1 in menu:
    order__total += menu[item__1]
    print(f"YOur item is {item__1} has been added to your order :  ")

else:
    print(f"Sorry, {item__1} is not available for our menu, please choose another item :")

another__item = input("Do you want to order another item? (Y/N) : ")
if (another__item == 'Y'):
    item__2 = input("Please choose your order sir or madam :")
    if item__2 in menu:
        order__total += menu[item__2]
        print(f"Your item is {item__2} has been added to your order :  ")

    else:
        print(f"Sorry {item__2} is not available for our menu, please choose another item :")


print(f"Your total amount for your order is : {order__total}")
