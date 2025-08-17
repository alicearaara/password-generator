import random
import string

def generate_password():
    """
    Generates a random password based on user-specified criteria.
    """
    print("--- Password Generator ---")

    while True:
        try:
            length = int(input("Enter the desired password length (minimum 8): "))
            if length >= 8:
                break
            else:
                print("Password length must be at least 8 characters.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    include_numbers = input("Include numbers? (y/n): ").lower() == 'y'
    include_symbols = input("Include special characters? (y/n): ").lower() == 'y'
    characters = string.ascii_letters
    
    if include_numbers:
        characters += string.digits
    if include_symbols:
        characters += string.punctuation

    # Use random.choice() to pick characters from the pool 'length' times.
    # The ''.join() method then combines these characters into a single string.
    password = ''.join(random.choice(characters) for i in range(length))
    print("\nGenerated Password:\n")
    print(password)

# This ensures the function runs only when the script is executed directly.
if __name__ == "__main__":
    generate_password()