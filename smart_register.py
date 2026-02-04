import time #imports time module to use the sleep() method

store_name = "Python Beans"

print("\n")

print("Hello! Welcome to Python Beans Coffee Shop!\n\n")

menu = {
    "Black Tea" : 3.00,
    "Americano" : 4.00,
    "Green Tea": 3.50,
    "Milkshake": 2.00
}

time.sleep(1.4)
customer_name = input("What is your name? ")
print("\n")

print(f"Great to have you, {customer_name}!")
time.sleep(1)
print("\n")
print(f"Here is the menu for today. \n\n")
time.sleep(1)

print("-------PYTHON BEANS MENU-------")
print("\n")
print(f"        Black Tea: ${menu['Black Tea']:.2f}")
print(f"        Americano: ${menu['Americano']:.2f}")
print(f"        Green Tea: ${menu['Green Tea']:.2f}")
print(f"        Milkshake: ${menu['Milkshake']:.2f}")


time.sleep(2.7) #longer time allows for user to read the menu before prompt
print("\n")
customer_order = input("What would you like to order? ")
time.sleep(1)
print("\n")
print("Sure thing!")
print("\n")
time.sleep(3) #longer time allows for a natural order processing feel
print(f"Here is your {customer_order} and here is a complimentary cookie. :)")
print("\n")




receipt = {
    "customer": "",
    "drink": "",
    "price": "",
}

receipt['customer'] = customer_name
receipt["drink"] = customer_order
receipt["price"] = menu.get(customer_order)

time.sleep(2)

print(f"Thank you for choosing {store_name}! \n")

time.sleep(1)
print("\n")
print("Here is your receipt.")

print("-------PYTHON BEANS RECEIPT-------")
print("\n")
print(f"        Customer: {receipt['customer']}")
print(f"        Order:    {receipt['drink']}")
print(f"        Total:    ${receipt['price']:.2f}")

print("\n")
time.sleep(2)

print(f"Have a nice day and we hope to see you again soon, {customer_name}!")