import sys
import random
from pyfiglet import Figlet

figlet = Figlet()

font= figlet.getFonts()

text=input("Input:")

if (len(sys.argv)== 1):
    random_font = random.choice(font)
    figlet.setFont(font=random_font)
    print(figlet.renderText(text))

elif (len(sys.argv)== 3 and sys.argv[1]=='-f'):
    font_name = sys.argv[2]
    if font_name  in font:
        figlet.setFont(font=font_name)
        print(figlet.renderText(text))
    else:
        sys.exit("Invalid usage")

else:
    sys.exit("Invalid usage")




