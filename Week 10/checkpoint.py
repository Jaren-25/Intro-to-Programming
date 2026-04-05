cart_items = []

user = ""

while user != "quit":
    user = input("What is to be added to the shopping list? ")
    if user != "quit":
        cart_items.append(user)

for i in range(len(cart_items)):
    cart_item = cart_items[i]
    print(f"{i}. {cart_item}")

replace_item = int(input("What item would you like to change? "))
new_item = input("What is the new item? ")

cart_items.pop(replace_item)
cart_items.insert(replace_item, new_item)

for i in range(len(cart_items)):
    cart_item = cart_items[i]
    print(f"{i}. {cart_item}")