word = input("Input: ")
output = ""

for i in word:
    if i.lower() not in ['a', 'e', 'i', 'o', 'u']:
        output += i

print("Output:", output)
