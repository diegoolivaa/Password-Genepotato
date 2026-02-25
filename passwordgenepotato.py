import random

letters = "abcdefghijklmnopqrstuvwxy"
numbers = "1234567890"
specials = "-/:;()$&@.,'"
chars = letters + numbers + specials

print("Your password is: ")
password = ""
for x in range(16):
    password += random.choice(chars)
        
print(password)
