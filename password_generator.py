# Python Password Generator
# Generate a random password based on user preferences.

import random

# Define available characters
letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
numbers = list("0123456789")
symbols = list("!#$%&()*+")

# Get user preferences
num_letters = int(input("How many letters would you like? "))
num_numbers = int(input("How many numbers would you like? "))
num_symbols = int(input("How many symbols would you like? "))

# Create an empty password list
password = []

# Select random letters
for i in range(num_letters):
    password.append(random.choice(letters))

# Select random numbers
for i in range(num_numbers):
    password.append(random.choice(numbers))

# Select random symbols
for i in range(num_symbols):
    password.append(random.choice(symbols))

# Shuffle the password characters
random.shuffle(password)

# Convert the list into a string
final_password = "".join(password)

# Display the generated password
print("Your generated password:", final_password)
