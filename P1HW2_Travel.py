# changed floats to ints as floats not covered until later in the book.

print("This program calculates and displays travel expenses\n")

# Request information

budget = int(input("Enter Budget: "))
print()

location = input("Enter your travel destination: ")

print()
fuel = int(input("How much do you think you will spend on gas? "))

print()

hotel = int(input("Approximately, how much will you need for accomodation/hotel? "))
print()

food = int(input("Last, how much do you need for food? "))

# add expenses

expenses = fuel + hotel+ food

remainAmount = budget - expenses

# display results

print("\n------------Travel Expenses------------")
print("Location:",location)
print("Initial Budget:",budget)
print("\nFuel:",fuel)
print("Accomodation:",hotel)
print("Food:",food)
print("\nRemaining Balance:",remainAmount)



