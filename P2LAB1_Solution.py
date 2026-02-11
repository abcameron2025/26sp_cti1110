#P2LAB1 - Using math expressions and formatting float values

#Import math module to use the constant, math.pi
import math

#Get a radius from the user
radius = float(input("What is the radius of the circle? "))
print()

#Calculate diameter
diameter = 2 * radius

#Display diameter with one decimal place
print(f"The diameter of the circle is {diameter:.1f}\n")

#Calculate circumference
circumference = 2 * math.pi * radius

#Display circumference with two decimal places
print(f"The circumference of the circle is {circumference:.2f}\n")

#Calculate area
area = math.pi * radius**2

#Display area with three decimal places
print(f"The area of the circle is {area:.3f}")
