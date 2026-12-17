# Justin Rife
# Module 7 - Arrays exercise 2
# Purpose: This program allows the user to enter coffee add-ins
# continually until the sentinel value "done" is entered. After
# each item, it displays the item's price or a message saying
# the item is not carried. After all items have been entered
# it displays the total price for the order

ADD_INS = ["whipped cream", "cinnamon", "chocolate sauce",
           "amaretto", "irish whiskey"]
PRICES = [0.89, 0.25, 0.59, 1.50, 1.75]

total_price = 2.00

add_in = input("Enter an add-in (done to stop): ").strip().lower()

while add_in != "done":
    found = False

    for index in range(len(ADD_INS)):
        if add_in == ADD_INS[index]:
            print(f"Price: ${PRICES[index]:.2f}")
            total_price = total_price + PRICES[index]
            found = True

    if found == False:
        print("Sorry, we do not carry that")

    add_in = input("Enter an add-in (done to stop): ").lower()

print(f"Total price: ${total_price:.2f}")
