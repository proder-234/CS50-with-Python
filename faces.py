def convert(text):
    text = text.replace(':)', '🙂')
    text = text.replace(':(', '🙁')
    return text

def main():
    face = input()
    face = convert(face)
    print(face)

main()
