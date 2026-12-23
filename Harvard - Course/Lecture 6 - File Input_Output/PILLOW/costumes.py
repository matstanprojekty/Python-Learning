import sys
from PIL import Image

raw_images = [Image.open(arg).convert("RGBA") for arg in sys.argv[1:]]

# 1. Find the largest width and height across all images
max_width = max(img.width for img in raw_images)
max_height = max(img.height for img in raw_images)

images = []
for img in raw_images:
    # 2. Create a uniform transparent canvas
    canvas = Image.new("RGBA", (max_width, max_height), (0, 0, 0, 0))
    
    # 3. Calculate the center position and paste the image onto the canvas
    x = (max_width - img.width) // 2
    y = (max_height - img.height) // 2
    canvas.paste(img, (x, y), img)
    
    images.append(canvas)

# 4. Save with disposal=2 so frames clear cleanly
images[0].save(
    "costumes.gif",
    save_all=True,
    append_images=images[1:],
    duration=200,
    loop=0,
    disposal=2,
)
