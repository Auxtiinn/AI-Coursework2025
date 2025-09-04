
# Function to calculate area of a square
def calculate_area(side):
    return side ** 2

# Function to calculate perimeter of a square
def calculate_perimeter(side):
    return 4 * side

# Main program
def main():
    # Ask the user to enter the side length
    side = float(input("Enter the side length of the square: "))

    # Call the functions
    area = calculate_area(side)
    perimeter = calculate_perimeter(side)

    # Display the results
    print(f"The area of the square is {area}")
    print(f"The perimeter of the square is {perimeter}")

# Run the main function
if __name__ == "__main__":
    main()
