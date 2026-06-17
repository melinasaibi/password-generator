import string
import secrets
length = int(input("what's the length of the password? "))
include_uppercase = input("include uppercase letters? (yes/no): ")
include_digits = input("include digits? (yes/no): ")
include_symbols = input("include symbols? (yes/no): ")
characters = string.ascii_lowercase
if include_uppercase == "yes":
    characters += string.ascii_uppercase
if include_digits == "yes":
    characters += string.digits
if include_symbols == "yes":
    characters += string.punctuation
password = ""
for _ in range(length):
    password += secrets.choice(characters)
print(password)
score = 0
if length > 12:
    score += 1
if include_uppercase == "yes":
    score += 1
if include_digits == "yes":
    score += 1
if include_symbols == "yes":
    score += 1
if score <= 1:
    print("the password is weak ⚠")
elif score > 2:
    print("the password is strong 💪")
else:
    print("the password is medium 😑")
