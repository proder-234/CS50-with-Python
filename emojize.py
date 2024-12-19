import emoji

text = input("Input: ")

output = emoji.emojize(text, language='alias')

print(f"Output: {output}")
