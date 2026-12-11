#Justin Rife
#12/10/26
#Module 6 - Exercise 1b
#Dash Cell Phone Company
#This program continually accepts customer text message data
#until 999 is entered for the area code, then calculates and
#displays the bill before and after taxes for each customer

#areaCode is the 3-digit area code, 999 is the sentinel to quit
#phoneNumber is the 7-digit phone number
#numMessages is the number of text messages sent
#billBeforeTax is the bill before the 14 percent tax is added
#taxAmount is the amount of tax
#billAfterTax is the bill after tax is added

areaCode= int(input("Enter area code (999 to quit): "))

while areaCode != 999:
    phoneNumber = int(input("Enter phone number (7 digits): "))
    numMessages = int(input("Enter number of text messages sent: "))

    if numMessages <= 100:
        billBeforeTax = 5.00
    elif numMessages <= 300:
        billBeforeTax = 5.00 + (numMessages - 100) * 0.03
    else:
        billBeforeTax = 5.00 + 200 * 0.03 + (numMessages - 300) * 0.02

    taxAmount = billBeforeTax * 0.14
    billAfterTax = billBeforeTax + taxAmount

    print("Area code:", areaCode)
    print("Phone number:",phoneNumber)
    print("Number of messages:", numMessages)
    print(f"Bill before tax: {billBeforeTax:.2f}")
    print(f"Bill after tax: {billAfterTax:.2f}")
    print()

    areaCode= int(input("Enter area code (999 to quit): "))

print("End of program")
