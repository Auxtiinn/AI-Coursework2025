
# Initialize an empty list
numbers = []

# Loop to collect 5 values from the user
for i in range(5):
    value = float(input(f"Enter value {i+1}: "))
    numbers.append(value)

# Calculate average
average = sum(numbers) / len(numbers)

# Display result
print(f"The numbers you entered are: {numbers}")
print(f"The average of the values is: {average}")
