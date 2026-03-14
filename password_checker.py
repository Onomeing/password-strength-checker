password = input("Enter a password: ")

length = len(password)

has_number = any(char.isdigit() for char in password)
has_upper = any(char.isupper() for char in password)

if length < 6:
    print("Weak password")
elif has_number and has_upper and length >= 8:
    print("Strong password")
else:
    print("Medium password")
