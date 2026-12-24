from PIL import Image
from PIL import ImageFilter

def main():
    with Image.open("image.jpg") as img:
        print(img.size)
        print(img.format)

        img = img.filter(ImageFilter.BLUR) # blur
        img = img.convert("L") # luminance (0 - 255)
        img = img.filter(ImageFilter.FIND_EDGES) # edges

        img = img.rotate(180) # rotation
        img.save("out.jpg")

main()