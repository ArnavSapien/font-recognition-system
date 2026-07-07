from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager
from pathlib import Path
import random
import os

OUTPUT_DIR = "dataset"
IMAGES_PER_FONT = 300
IMAGE_SIZE = (224, 224)

TEXT_SAMPLES = [
    "Machine Learning",
    "Font Recognition",
    "Artificial Intelligence",
    "Hello World",
    "Python Project",
    "Deep Learning",
    "Data Science",
    "Computer Vision"
]

SKIP_FONTS = [
    "Wingdings",
    "Webdings",
    "Marlett",
    "Segoe UI Emoji",
    "Segoe UI Symbol",
    "Segoe Fluent Icons",
    "Segoe MDL2 Assets"
]

fonts = font_manager.fontManager.ttflist

usable_fonts = [
    font for font in fonts
    if font.name not in SKIP_FONTS
    and font.fname.lower().endswith((".ttf", ".otf"))
]

print(f"Found {len(usable_fonts)} usable fonts")

for font in usable_fonts:
    font_name = font.name.replace(" ", "_").replace("/", "_")
    font_path = font.fname

    train_dir = Path(OUTPUT_DIR) / "train" / font_name
    test_dir = Path(OUTPUT_DIR) / "test" / font_name

    train_dir.mkdir(parents=True, exist_ok=True)
    test_dir.mkdir(parents=True, exist_ok=True)

    for i in range(IMAGES_PER_FONT):
        text = random.choice(TEXT_SAMPLES)
        font_size = random.randint(24, 48)

        try:
            pil_font = ImageFont.truetype(font_path, font_size)
        except:
            continue

        image = Image.new("RGB", IMAGE_SIZE, "white")
        draw = ImageDraw.Draw(image)

        x = random.randint(10, 40)
        y = random.randint(60, 120)

        draw.text((x, y), text, font=pil_font, fill="black")

        if i < int(IMAGES_PER_FONT * 0.8):
            save_path = train_dir / f"{font_name}_{i}.png"
        else:
            save_path = test_dir / f"{font_name}_{i}.png"

        image.save(save_path)

print("Dataset generated successfully!")