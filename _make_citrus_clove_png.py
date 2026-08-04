from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

root = Path(r"c:\Users\Samrat\OneDrive - Texas Education Network\Desktop\Django2\professional_django")
png_path = root / "myapp" / "static" / "images" / "citrus-clove-candle.png"

canvas = Image.new("RGBA", (1400, 1100), (0, 0, 0, 0))

# Background studio glow similar to the reference, but transparent overall.
background = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
bg_draw = ImageDraw.Draw(background)
bg_draw.rectangle((0, 0, 1400, 1100), fill=(223, 203, 183, 18))
bg_draw.ellipse((120, 120, 1280, 1000), fill=(193, 169, 144, 26))
canvas = Image.alpha_composite(canvas, background.filter(ImageFilter.GaussianBlur(20)))

# Soft shadow beneath objects.
shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
shadow_draw = ImageDraw.Draw(shadow)
shadow_draw.ellipse((600, 770, 1090, 900), fill=(73, 47, 28, 65))
shadow_draw.ellipse((165, 790, 565, 900), fill=(73, 47, 28, 38))
canvas = Image.alpha_composite(canvas, shadow.filter(ImageFilter.GaussianBlur(18)))

# Left-side plant leaves for atmosphere.
plant = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
pd = ImageDraw.Draw(plant)
leaf_green = (41, 64, 48, 255)
stem = (72, 88, 62, 255)
pd.line((60, 120, 145, 260), fill=stem, width=10)
pd.line((100, 40, 165, 180), fill=stem, width=8)
for x, y, rx, ry, angle in [
    (38, 88, 28, 14, -28), (72, 142, 30, 15, 18), (112, 195, 28, 14, -18),
    (28, 24, 26, 12, -28), (78, 52, 24, 12, 15), (120, 95, 25, 12, -20),
    (130, 154, 26, 13, 24), (150, 214, 24, 12, -22),
]:
    leaf = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(leaf)
    ld.ellipse((x - rx, y - ry, x + rx, y + ry), fill=leaf_green)
    leaf = leaf.rotate(angle, resample=Image.Resampling.BICUBIC, center=(x, y))
    plant = Image.alpha_composite(plant, leaf)
canvas = Image.alpha_composite(canvas, plant.filter(ImageFilter.GaussianBlur(0.5)))

# Box behind candle.
box = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
bd = ImageDraw.Draw(box)
bd.rounded_rectangle((170, 250, 520, 760), radius=12, fill=(218, 196, 170, 255))
bd.rounded_rectangle((198, 250, 500, 760), radius=8, fill=(244, 238, 230, 255))
bd.rectangle((198, 250, 500, 320), fill=(248, 246, 242, 255))
bd.rectangle((198, 720, 500, 760), fill=(190, 179, 167, 255))
bd.rectangle((198, 320, 500, 720), fill=(252, 250, 246, 255))
# printed label strip
bd.rectangle((210, 330, 488, 700), outline=(187, 196, 198, 255), width=2)
bd.rectangle((230, 350, 470, 680), fill=(248, 248, 245, 255))
# label bands
for y in [350, 384, 418, 634, 668]:
    bd.rectangle((230, y, 470, y + 10), fill=(196, 206, 208, 255))
canvas = Image.alpha_composite(canvas, box)

# Candle jar on the right.
jar = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
jd = ImageDraw.Draw(jar)
# amber glass body
jd.rounded_rectangle((650, 260, 1110, 820), radius=38, fill=(176, 66, 18, 250))
jd.rounded_rectangle((680, 284, 1080, 796), radius=32, fill=(185, 76, 24, 190))
# glass rim and base
jd.ellipse((650, 238, 1110, 316), fill=(112, 54, 16, 255))
jd.ellipse((672, 250, 1088, 308), fill=(223, 152, 89, 150))
jd.ellipse((650, 760, 1110, 840), fill=(68, 31, 13, 240))
# glow from flame through glass
jd.ellipse((700, 300, 1060, 430), fill=(255, 203, 122, 30))
jd.ellipse((715, 315, 1045, 500), fill=(255, 203, 122, 24))
canvas = Image.alpha_composite(canvas, jar)

# Label on the candle.
label = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
ld = ImageDraw.Draw(label)
ld.rounded_rectangle((785, 420, 980, 610), radius=6, fill=(225, 217, 213, 240))
ld.rounded_rectangle((805, 438, 960, 592), radius=4, fill=(238, 233, 230, 220))
ld.ellipse((855, 450, 915, 510), outline=(105, 99, 99, 255), width=4)
ld.text((875, 486), "B", fill=(78, 72, 72, 255), anchor="mm")
ld.ellipse((842, 438, 928, 548), outline=(105, 99, 99, 255), width=3)
ld.text((875, 462), "BEGONIA", fill=(110, 102, 102, 255), anchor="mm")
ld.text((875, 535), "&", fill=(78, 72, 72, 255), anchor="mm")
ld.text((875, 564), "BENCE", fill=(110, 102, 102, 255), anchor="mm")
canvas = Image.alpha_composite(canvas, label)

# Candle flame.
flame = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
fd = ImageDraw.Draw(flame)
fd.polygon([(877, 188), (905, 260), (877, 326), (848, 260)], fill=(255, 196, 89, 255))
fd.polygon([(877, 214), (892, 258), (877, 286), (862, 258)], fill=(255, 246, 214, 255))
fd.rounded_rectangle((872, 274, 882, 322), radius=4, fill=(84, 55, 34, 255))
canvas = Image.alpha_composite(canvas, flame.filter(ImageFilter.GaussianBlur(0.3)))

# Warm candle glow.
glow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse((710, 120, 1040, 520), fill=(255, 214, 158, 34))
canvas = Image.alpha_composite(canvas, glow.filter(ImageFilter.GaussianBlur(25)))

# Subtle edge highlight on jar.
highlight = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
hd = ImageDraw.Draw(highlight)
hd.rounded_rectangle((676, 272, 722, 790), radius=18, fill=(255, 236, 212, 24))
canvas = Image.alpha_composite(canvas, highlight.filter(ImageFilter.GaussianBlur(6)))

bbox = canvas.getbbox()
if bbox is None:
    raise RuntimeError("No visible content rendered")

# Crop tightly with 16px padding to satisfy the request.
pad = 16
left = max(0, bbox[0] - pad)
top = max(0, bbox[1] - pad)
right = min(canvas.width, bbox[2] + pad)
bottom = min(canvas.height, bbox[3] + pad)
canvas.crop((left, top, right, bottom)).save(png_path, format="PNG", optimize=True)
print(f"Saved {png_path}")
