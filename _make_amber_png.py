from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


root = Path(r"c:\Users\Samrat\OneDrive - Texas Education Network\Desktop\Django2\professional_django")
png_path = root / "myapp" / "static" / "images" / "amber-vanilla-candle.png"

canvas = Image.new("RGBA", (900, 900), (0, 0, 0, 0))

# Glow behind the flame.
for radius, alpha in [(190, 26), (150, 34), (110, 44)]:
    glow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    glow_draw.ellipse((450 - radius, 245 - radius, 450 + radius, 245 + radius), fill=(255, 232, 166, alpha))
    canvas = Image.alpha_composite(canvas, glow.filter(ImageFilter.GaussianBlur(12)))

# Soft shadow under the jar.
shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
shadow_draw = ImageDraw.Draw(shadow)
shadow_draw.ellipse((245, 670, 655, 730), fill=(110, 80, 45, 42))
canvas = Image.alpha_composite(canvas, shadow.filter(ImageFilter.GaussianBlur(18)))

draw = ImageDraw.Draw(canvas)

# Candle jar body.
draw.rounded_rectangle((260, 160, 640, 700), radius=42, fill=(43, 33, 31, 242))

# Glass highlights.
highlight = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
hd = ImageDraw.Draw(highlight)
hd.rounded_rectangle((278, 176, 362, 684), radius=28, fill=(255, 240, 205, 30))
hd.rounded_rectangle((286, 182, 332, 678), radius=24, fill=(255, 255, 255, 28))
canvas = Image.alpha_composite(canvas, highlight.filter(ImageFilter.GaussianBlur(5)))

amber = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
ad = ImageDraw.Draw(amber)
ad.rounded_rectangle((276, 172, 624, 688), radius=36, fill=(193, 129, 37, 40))
canvas = Image.alpha_composite(canvas, amber)

draw = ImageDraw.Draw(canvas)

# Wax.
wax = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
wd = ImageDraw.Draw(wax)
wd.rounded_rectangle((300, 240, 600, 600), radius=44, fill=(244, 217, 135, 255))
wd.ellipse((285, 208, 615, 270), fill=(248, 228, 168, 220))
canvas = Image.alpha_composite(canvas, wax)

# Label.
label = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
ld = ImageDraw.Draw(label)
ld.rounded_rectangle((322, 315, 578, 515), radius=4, fill=(252, 248, 239, 255), outline=(204, 185, 157, 255), width=2)
canvas = Image.alpha_composite(canvas, label)

try:
    title_font = ImageFont.truetype("C:/Windows/Fonts/Georgia.ttf", 34)
    small_font = ImageFont.truetype("C:/Windows/Fonts/Arial.ttf", 11)
    tiny_font = ImageFont.truetype("C:/Windows/Fonts/Arial.ttf", 10)
except Exception:
    title_font = ImageFont.load_default()
    small_font = ImageFont.load_default()
    tiny_font = ImageFont.load_default()

draw = ImageDraw.Draw(canvas)
center_x = 450
draw.text((center_x, 355), "Amber & Vanilla", font=title_font, fill=(95, 74, 58, 255), anchor="mm")
draw.text((center_x, 390), "ORIGINAL HAND-POURED BLEND", font=small_font, fill=(126, 106, 92, 255), anchor="mm")
draw.text((center_x, 418), "Warm vanilla, amber resin, and sandalwood", font=tiny_font, fill=(109, 90, 77, 255), anchor="mm")
draw.text((center_x, 448), "Soy wax candle", font=tiny_font, fill=(109, 90, 77, 255), anchor="mm")
draw.text((center_x, 480), "GLOWLY", font=small_font, fill=(140, 108, 65, 255), anchor="mm")

# Wick and flame.
wick = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
wd2 = ImageDraw.Draw(wick)
wd2.rounded_rectangle((446, 192, 454, 250), radius=4, fill=(86, 70, 58, 255))
wd2.polygon([(450, 150), (472, 190), (450, 226), (428, 190)], fill=(255, 207, 114, 255))
wd2.polygon([(450, 163), (462, 190), (450, 208), (438, 190)], fill=(255, 243, 201, 255))
canvas = Image.alpha_composite(canvas, wick)

bbox = canvas.getbbox()
if bbox is None:
    raise RuntimeError("Rendered candle has no visible pixels")

pad = 18
left = max(0, bbox[0] - pad)
top = max(0, bbox[1] - pad)
right = min(canvas.width, bbox[2] + pad)
bottom = min(canvas.height, bbox[3] + pad)

canvas.crop((left, top, right, bottom)).save(png_path, format="PNG", optimize=True)
print(f"Saved {png_path}")
