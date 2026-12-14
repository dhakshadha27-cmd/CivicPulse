"""
Starter notebook script: dataset exploration.

Run in Google Colab or locally after downloading and extracting your dataset.
This script does not assume a particular folder layout; update IMAGE_DIR.
"""

from pathlib import Path
from PIL import Image
import matplotlib.pyplot as plt

# TODO: Change this to the folder containing your extracted road images.
IMAGE_DIR = Path("data/raw/images")

image_extensions = {".jpg", ".jpeg", ".png"}
image_paths = [
    p for p in IMAGE_DIR.rglob("*")
    if p.suffix.lower() in image_extensions
] if IMAGE_DIR.exists() else []

print("Images found:", len(image_paths))

for path in image_paths[:5]:
    try:
        image = Image.open(path).convert("RGB")
        plt.figure(figsize=(9, 5))
        plt.imshow(image)
        plt.title(path.name)
        plt.axis("off")
        plt.show()
    except Exception as exc:
        print("Could not open", path, exc)

# TODO:
# 1. Inspect the dataset's annotation format.
# 2. Count examples in each damage category.
# 3. Check missing or unreadable images.
# 4. Convert annotations to YOLO format only after confirming the source schema.
