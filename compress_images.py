import os
from PIL import Image

# Folder with images
input_folder = "images"
output_folder = "compressed_images"

# Create output folder if not exists
os.makedirs(output_folder, exist_ok=True)

# Loop through images
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg")):
        filepath = os.path.join(input_folder, filename)
        img = Image.open(filepath)

        # Convert to RGB (removes transparency if PNG)
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

        # Save with optimization
        output_path = os.path.join(output_folder, filename)
        img.save(output_path, optimize=True, quality=70)  # quality 70 is a good balance

        print(f"Compressed: {filename} -> {output_path}")
