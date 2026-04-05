
cart_items = []
cart_prices = []
menus = ["Add item", "View cart", "Remove cart", "Compute total", "Quit"]

user = 0
item = ""
price = 0.00
total = 0.00


while user != 5:
    try:
        for item, menu in enumerate(menus):
            print(f"{item + 1}. {menu}")


        user = int(input("Please type the number of the action you want: "))


        if user == 1:
            print()
            while item != "quit":
                try:
                    item = input("What item would you like to add? (Type 'quit' when finished) ")

                    if item != "quit":
                        price = float(input(f"What is the price of '{item}'? "))
                        cart_items.append(item)
                        cart_prices.append(price)
                        print(f"'{item}' has been added to the cart.")
                        print()
                except:
                    print("Invalid entry")
            #user = 0

        elif user == 2:
            print()
            if len(cart_items) > 0:
                print("The contents of the shopping cart are:")
                for i, cart_item in enumerate(cart_items):
                    cart_price = cart_prices[i]
                    print(f"{i + 1}. {cart_item.capitalize()} - ${cart_price:.2f}")
                    #user = 0
            else:
                print("Your cart is empty")
            print()

        elif user == 3:
            print()
            #print("This is a future feature")
            #print()
            remove = 9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
            while remove > len(cart_items):
                remove = int(input("What item would you like to remove? "))
                remove = remove - 1
                if remove > len(cart_items):
                    print("You have made an invalid choice")
                elif len(cart_items) == 0:
                    print("You have nothing to remove")
                else:
                    cart_items.pop(remove)
                    cart_prices.pop(remove)
                    print("Item Removed")

            #user = 0
            print()

        elif user == 4:
            print()
            # print("This is a future feature")
            # print()
            total = sum(cart_prices)
            print(f"The total price of you shopping cart is: ${total:.2f}")
            #user = 0
            print()

        elif user == 5:
            "space"
        else:
            print("Please type a valid entry\n")
            print()
    except:
        print("Invalid Entry")
print("Thank You. Goodbye.")