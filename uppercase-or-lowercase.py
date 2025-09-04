
# Function to check case of a character
def check_case(ch):
    if ch.isupper():
        return "Uppercase"
    elif ch.islower():
        return "Lowercase"
    else:
        return "Not a letter"

# Main program
def main():
    # Ask the user for a character
    char = input("Enter a single character: ")

    # Ensure only one character was entered
    if len(char) != 1:
        print("Please enter exactly one character.")
    else:
        result = check_case(char)
        print(f"The character '{char}' is {result}.")

# Run the main function
if __name__ == "__main__":
    main()
