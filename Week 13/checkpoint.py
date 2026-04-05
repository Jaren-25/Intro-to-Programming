def display_regular(message):
    return message
def display_uppercase(message):
    return message.upper()
def display_lowercase(message):
    return message.lower()

user = input("What is your message? ")

print(display_regular(user))
print(display_uppercase(user))
print(display_lowercase(user))