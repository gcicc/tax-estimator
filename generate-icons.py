"""Icons for 1099 Tax Estimator."""
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow"])
    from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

SIZES = {"icon-180.png": 180, "icon-192.png": 192, "icon-512.png": 512}
ROOT = Path(__file__).parent

for fname, size in SIZES.items():
    img = Image.new("RGBA", (size, size), (13, 17, 23, 255))
    draw = ImageDraw.Draw(img)
    cx, cy = size // 2, size // 2
    # Dollar sign
    fs = size // 2
    draw.text((cx - fs // 4, cy - fs // 2), "$", fill=(196, 168, 130, 220))
    # Circle border
    m = size // 7
    draw.ellipse([m, m, size - m, size - m], outline=(196, 168, 130, 60), width=max(2, size // 60))
    # Small calculator lines
    lw = max(1, size // 80)
    for i in range(3):
        y = cy + size // 6 + i * (size // 12)
        draw.line([cx - size // 5, y, cx + size // 5, y], fill=(196, 168, 130, 40), width=lw)
    img.save(ROOT / fname)

print("  tax-estimator: icons done")
