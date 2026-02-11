#P2HW2 - Getting user input and displaying output with a dictionary

#Create the dictionary. The car model is the key (unique) and the mpg is the value
cars = {"Camaro" : 18.21, "Prius" : 52.36, "Model S" : 110, "Silverado" : 26}

#Display Results - Show a list of all keys in the dictionary
keys = cars.keys()
print(keys)
print()

#Get user input - Get the vehicle that the user wants to search for
car_input = input("Enter a vehicle to see it's mpg: ")
print()

#Get the value that corresponds to the key given by the user. Assign it to a variable
mpg_output = cars[car_input]

#Display output using an f-string
print(f"The {car_input} gets {mpg_output} mpg.\n")

#Get the distance in miles that will be driven. Convert to float
distance = float(input(f"How many miles will you drive the {car_input}? "))
print()

#Calculate gallons of gas needed
gallons_needed = distance/mpg_output

#Output gallons of gas needed to drive the specified vehicle the given number of miles. Use f-string
print(f"{gallons_needed:.2f} gallon(s) of gas are needed to drive the {car_input} {distance} miles.")



