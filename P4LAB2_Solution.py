# -*- coding: utf-8 -*-
"""
Created on Wed May 22 15:27:23 2024

@author: milsteam4144
"""

#P4LAB2
#Using while loop and for loop

runagain = "yes"



while runagain == "yes":
    
    number = int(input("Enter an integer: "))
    print("\n")
    
    if number >= 0:
        for i in range(1, 12 + 1):
            print(f"{number} * {i} = {number * i}")
        print("\n")
    else:
        print("This program does not handle negative numbers")
        print("\n")
        
    runagain = input("Would you like to run the program again? ")
    print("\n")
    
#This happens after the loop breaks
print("Exiting program...")
        