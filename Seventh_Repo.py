# # Asks for number of months and prints the seasons.
seasons_of_the_year = ("Winter","Spring", "Summer", "Autumn")
#seasons_of_the_year = ("Spring", "Summer", "Autumn","Winter")- wrong.
#if dec starts with winter: winter should be the 1st in list
month = int(input('Please enter the number of the month (1-12): '))
season = (month % 12) // 3
print ('The Season is', seasons_of_the_year[season])

# Enter the names until empty string
# After each name print new or existing name
# List out names one by one
names = set ()
while True:
    name = str(input("Please enter the name : "))
    if name == "":
        break
    if name in names:
        print("Existing Name")
    else :
        print("New Name")
        names.add(name)
        print("\nNames Entered : " )
        for name in names:
            print(name)

# Add new airport
# search existing airport
# Quit
airports = {}
while True:
    print("Choose an Option : ")
    print(" 1 - Enter Airport : ")
    print(" 2 - Fetch Data : ")
    print(" 3 - Exit :")

    Choice = input ("Enter your choice : ")

    if Choice == "1":
        ICAO = input("Enter ICAO : ")
        name = input("Enter Name : ")
        airports[ICAO] = name
        print ('Airport added.')

    elif choice == "2":
        ICAO = input("Enter ICAO : ")
        if ICAO in airports:
            name = input("Enter Name : " , airports[ICAO])

        else:
            print('Airport Not Found.')

    elif choice == "3":
            print('Programme execution Ended')
            break
    else:
         print('Invalid choice')





