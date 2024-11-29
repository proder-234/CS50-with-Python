num1,sign, num2= input("Expression: ").split()

if (sign=="+"):
    result= int(num1)+int(num2)
elif (sign=="-"):
    result= int(num1)-int(num2)
elif (sign=="*"):
    result= int(num1)*int(num2)
elif (sign=="/"):
    if (int(num2) != 0):
        result= int(num1)/int(num2)
print(f"{result:.1f}")
