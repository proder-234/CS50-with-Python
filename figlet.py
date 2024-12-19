import sys
import random
from pyfiglet import Figlet

figlet = Figlet()
fonts = figlet.getFonts()

if len(sys.argv) == 1:
    random_font = random.choice(fonts)
    figlet.setFont(font=random_font)

elif len(sys.argv) == 3 and (sys.argv[1] == '-f' or sys.argv[1] == '--font'):
    font_name = sys.argv[2]
    if font_name in fonts:
        figlet.setFont(font=font_name)
    else:
        sys.exit("Invalid usage")

else:
    sys.exit("Invalid usage")

text = input("Input: ")
print(figlet.renderText(text))
