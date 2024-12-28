import validators

email = input("What's your email address? ")

if (match := validators.email(email)):
    print("Valid")
    
else:
    print("Invalid")
