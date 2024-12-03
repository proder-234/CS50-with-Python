text = input("camelCase: ")
result = ""
index = 0

for char in text:
    if index == 0:
        result += char.lower()
    elif char.isupper():
        result += '_' + char.lower()
    else:
        result += char
    index += 1

print("snake_case:", result)
