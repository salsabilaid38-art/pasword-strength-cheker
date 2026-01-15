assword = input("Enter password: ")
length = len(password)

has_upper = False
has_lower = False
has_digit = False
has_symbol = False
symbol = "@#$_&-+()/*:;!?"

for char in password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_digit = True
    elif char in symbol:
        has_symbol = True

# Score
score = 0

# Password length
if len(password) >= 8:
    score += 1

# Upper case
if has_upper:
    score += 1

# Lower case
if has_lower:
    score += 1

# Digit
if has_digit:
    score += 1

# Symbol
if has_symbol:
    score += 1

# Strength
if score <= 2:
    strength = "Weak"
elif score == 3 or score == 4:
    strength = "Medium"
else:
    strength = "Strong"

print("\nTest Result")
print("Strength:", strength)
print("Score:", score, "/5")
