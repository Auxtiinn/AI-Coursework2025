
import math  # to use the value of pi

# Ask the user for the radius
radius = float(input("Enter the radius of the sphere: "))

# Calculate the volume using the formula (4/3) * π * r^3
volume = (4/3) * math.pi * (radius ** 3)

# Print the result
print(f"The volume of the sphere with radius {radius} is {volume:.2f}")
