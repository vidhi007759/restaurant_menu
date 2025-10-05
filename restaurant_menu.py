#Define the menu of restaurant 
menu = {
    'pizza':360,
    'pasta':180,
    'corn sandwich':80,
    'aloo tikki burger':130,
    'masala tea':50,
    'simple dosa':80,
    'masala dosa':120,
    'salad':60,
    'coffee':90,
}

print("welcome to LACHIBOLALA Restaurant")
print("pizza: Rs360 pasta:Rs180 corn sandwich Rs:80 aloo tikki burger: Rs130 masala tea: Rs50 simple dosa: Rs80 masala dosa: Rs120 salad: Rs60 coffee: Rs90")

order_toral = 0
#360 + 60 = 420

item_1 = input("enter the name of item you would like to order sir/mam = ")
if item_1 in menu:
    order_toral += menu[item_1] #0 + 50
    print(f"your item {item_1} has been added to your order")

else:
    print(f"ordered item {item_1} is not avaialable yet!")

another_order = input("would you like to order something else sir/madam? (yes/no) ")
if another_order == "yes":
    item_2 = input("enter the name of second item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item {item_2} has been added to order")
    else:
        print(f"ordered item{item_2} is not available!")    

print(f"the total amount of items to pay is{order_toral}")