def first_letters(plates):
    if len(plates) >= 2 and len(plates) <=6 and plates[0].isalpha() and plates[1].isalpha():
        return True

def allow(plates):
    for char in plates:
        if char.isalnum()!= True :
            return False
    return True

def order(plates):
    for i in range(len(plates)):
        if plates[i].isnumeric()==True:
            if plates[i:].isnumeric()== False or plates[i] =='0':
              return False
            return True
    return True

def is_valid(plates):
    if first_letters(plates) and allow(plates) and order(plates):
        return True

def main():
    plates = input("Plate: ")
    if is_valid(plates):
        print("Valid")
    else:
        print("Invalid")

main()
