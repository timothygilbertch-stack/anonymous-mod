"""
Utility script: generates the null_skin.png texture required by the mod.

Run once before building:
    python generate_null_skin.py

Output:
    src/main/resources/assets/anonymous-mod/textures/entity/null_skin.png

A standard Minecraft skin sheet is 64×64 pixels.
This script produces a fully black (RGBA 0,0,0,255) skin so the player
appears as a solid black silhouette – the "Null" look.

If you prefer a partially transparent "ghost" look, change the alpha below.
Requires: Pillow  (pip install Pillow)
"""

import os
from PIL import Image

OUTPUT_PATH = os.path.join(
    "src", "main", "resources",
    "assets", "anonymous-mod", "textures", "entity", "null_skin.png"
)

WIDTH, HEIGHT = 64, 64

# Black, fully opaque  →  solid silhouette
# Change to (0, 0, 0, 100) for a translucent ghost effect
FILL_COLOR = (0, 0, 0, 255)


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    img = Image.new("RGBA", (WIDTH, HEIGHT), FILL_COLOR)
    img.save(OUTPUT_PATH)
    print(f"[anonymous-mod] null_skin.png written to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
