
def convert(text):
    if ':)' in text:
        text = text.replace(':)', '🙂')
    if ':(' in text:
        text = text.replace(':(', '😐')
    return text

def main():
    face= input()
    face=convert(face)
    print(face)

main()
