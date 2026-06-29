import random
import string

def generate_password(length=12, use_upper=True, use_digits=True, use_symbols=True):
    # Define possible characters
    chars = string.ascii_lowercase
    if use_upper:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation

    # Generate password
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

# --- Run it ---
print("=== PASSWORD GENERATOR ===")
length = int(input("Enter password length: "))
use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
use_digits = input("Include digits? (y/n): ").lower() == 'y'
use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

password = generate_password(length, use_upper, use_digits, use_symbols)
print("\nYour generated password is:\n", password)
