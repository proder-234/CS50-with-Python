import sys
from PIL import Image

try:
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")


    input_file = sys.argv[1].lower()
    output_file = sys.argv[2].lower()

    valid_extensions = ('.jpg', '.jpeg', '.png')
    if not input_file.endswith(valid_extensions):
        sys.exit("Invalid input")
    elif not output_file.endswith(valid_extensions):
        sys.exit("Invalid output")

    if input_file[-4:] != output_file[-4:]:
        sys.exit("Input and output have different extension")

    base_image = Image.open(input_file)
    shirt = Image.open("shirt.png")

    base_width, base_height = base_image.size

    shirt = shirt.resize((base_width, base_height))

    base_image.paste(shirt,(0,0), shirt)

    base_image.save(output_file)

except FileNotFoundError:
    sys.exit(f"Input does not exist")


