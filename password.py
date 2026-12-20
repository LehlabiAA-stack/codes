import secrets
import string

length = int(input("Password length: "))

if length < 1:
    print("Password length must be at least 1.")
else:
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(secrets.choice(characters) for _ in range(length))
    print(password)
