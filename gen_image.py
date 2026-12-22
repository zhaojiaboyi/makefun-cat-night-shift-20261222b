#!/usr/bin/env python3
"""Build-time only: draw a cat working the night shift at a convenience store."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W = H = 1024
img = Image.new("RGB", (W, H), (18, 24, 54))
d = ImageDraw.Draw(img, "RGBA")

def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            pass
    return ImageFont.load_default()

# store interior wall and floor
d.rectangle([0, 0, W, 760], fill=(38, 48, 92))
d.rectangle([0, 760, W, H], fill=(52, 44, 66))
for x in range(0, W, 128):
    d.line([(x, 760), (x - 80, H)], fill=(70, 60, 88), width=4)
d.rectangle([0, 752, W, 766], fill=(255, 196, 86))

# window with moon and stars (night outside)
d.rounded_rectangle([56, 64, 430, 430], 28, fill=(10, 16, 44), outline=(190, 210, 255), width=10)
d.ellipse([300, 96, 392, 188], fill=(250, 240, 190))
d.ellipse([272, 88, 356, 176], fill=(10, 16, 44))
for sx, sy in [(110,120),(180,210),(130,320),(250,140),(340,300),(90,250),(220,360),(380,390)]:
    d.ellipse([sx-5, sy-5, sx+5, sy+5], fill=(255,255,220))
d.line([(243,64),(243,430)], fill=(190,210,255), width=8)
d.line([(56,247),(430,247)], fill=(190,210,255), width=8)

# neon OPEN sign
d.rounded_rectangle([110, 452, 376, 548], 24, fill=(24,20,52), outline=(255,92,168), width=8)
d.text((243, 500), "OPEN 24H", font=font(42), fill=(255,150,205), anchor="mm")

# shelves right with colorful goods
for shelf_y in (150, 300, 450):
    d.rectangle([610, shelf_y+96, 980, shelf_y+112], fill=(150, 104, 62))
    colors = [(235,80,80),(80,190,120),(90,150,240),(245,190,70),(190,110,235),(80,210,210)]
    for i in range(6):
        x = 628 + i*58
        c = colors[(i + shelf_y//150) % len(colors)]
        d.rounded_rectangle([x, shelf_y, x+42, shelf_y+96], 8, fill=c)
        d.rectangle([x+7, shelf_y+28, x+35, shelf_y+58], fill=(255,255,255,190))
d.text((795, 92), "SNACKS", font=font(44), fill=(255,220,130), anchor="mm")

# hanging lamp glow
d.polygon([(512,0),(430,150),(594,150)], fill=(255,214,120,70))
d.ellipse([452,128,572,190], fill=(255,205,92))
d.rectangle([500,0,524,132], fill=(30,30,40))

# counter
d.rounded_rectangle([120, 700, 904, 920], 22, fill=(112, 72, 48), outline=(70,42,28), width=6)
d.rectangle([120, 700, 904, 748], fill=(196, 138, 86))
for x in range(170, 900, 110):
    d.line([(x,760),(x,900)], fill=(88,54,36), width=5)

# register / scanner on counter left
d.rounded_rectangle([168, 560, 360, 706], 16, fill=(42,48,66), outline=(160,180,220), width=5)
d.rounded_rectangle([190, 582, 338, 648], 10, fill=(140,240,190))
d.text((264, 615), "$ 3.50", font=font(36), fill=(20,60,40), anchor="mm")
for r in range(2):
    for c in range(4):
        d.ellipse([198+c*38, 662+r*22, 222+c*38, 680+r*22], fill=(220,228,245))

# items on counter: milk, noodles, fish can
d.rectangle([690, 600, 750, 706], fill=(245,245,250))
d.polygon([(690,600),(720,566),(750,600)], fill=(90,150,240))
d.text((720, 652), "MILK", font=font(20), fill=(60,90,160), anchor="mm")
d.rounded_rectangle([766, 624, 850, 706], 12, fill=(235,90,70))
d.text((808, 665), "RAMEN", font=font(22), fill=(255,255,255), anchor="mm")

# CAT behind counter, center
cx, cy = 512, 470
# tail curling up right side
d.arc([610, 470, 760, 700], start=300, end=120, fill=(238,150,62), width=42)
d.ellipse([700,452,758,512], fill=(255,240,220))
# body with apron
d.ellipse([392, 520, 632, 760], fill=(238,150,62))
d.polygon([(442,560),(582,560),(612,748),(412,748)], fill=(46,150,140))
d.rectangle([442,560,582,606], fill=(34,116,108))
d.text((535, 665), "STAFF", font=font(38), fill=(255,255,255), anchor="mm")
# stripes on body sides
for yy in (590, 640, 690):
    d.line([(402,yy),(448,yy+14)], fill=(190,105,38), width=10)
    d.line([(622,yy),(576,yy+14)], fill=(190,105,38), width=10)
# head
d.ellipse([372, 250, 652, 560], fill=(246,164,72))
# ears
d.polygon([(398,300),(420,168),(510,258)], fill=(246,164,72))
d.polygon([(626,300),(604,168),(514,258)], fill=(246,164,72))
d.polygon([(418,282),(432,208),(482,262)], fill=(255,170,180))
d.polygon([(606,282),(592,208),(542,262)], fill=(255,170,180))
# forehead stripes
for dx in (-52, 0, 52):
    d.line([(512+dx, 268), (512+dx, 318)], fill=(190,105,38), width=11)
# muzzle
d.ellipse([442, 420, 582, 530], fill=(255,238,214))
# sleepy half-closed eyes (night shift!)
for ex in (452, 572):
    d.ellipse([ex-34, 368, ex+34, 424], fill=(255,255,255))
    d.ellipse([ex-13, 382, ex+13, 420], fill=(32,28,40))
    d.rectangle([ex-38, 360, ex+38, 392], fill=(246,164,72))
    d.arc([ex-38, 356, ex+38, 410], start=200, end=340, fill=(120,70,30), width=6)
# nose + mouth + whiskers
d.polygon([(492,446),(532,446),(512,470)], fill=(232,105,130))
d.arc([462,452,512,502], start=20, end=150, fill=(120,70,30), width=6)
d.arc([512,452,562,502], start=30, end=160, fill=(120,70,30), width=6)
for wy, dy in [(452,-14),(472,0),(492,14)]:
    d.line([(448,wy),(330,wy+dy)], fill=(255,255,255), width=5)
    d.line([(576,wy),(694,wy+dy)], fill=(255,255,255), width=5)
# cheeks
d.ellipse([398,438,462,486], fill=(255,150,150,110))
d.ellipse([562,438,626,486], fill=(255,150,150,110))
# staff cap
d.pieslice([396,196,628,360], start=180, end=360, fill=(46,150,140))
d.rounded_rectangle([386,272,638,306], 16, fill=(34,116,108))
d.ellipse([486,214,538,256], fill=(255,214,92))
d.text((512, 235), "MART", font=font(20), fill=(90,60,20), anchor="mm")
# paw raised waving / scanning
d.line([(610,600),(716,500)], fill=(238,150,62), width=54)
d.ellipse([682,442,762,526], fill=(246,164,72))
for dx in (-24, 0, 24):
    d.ellipse([722+dx-13, 424, 722+dx+13, 462], fill=(255,190,200))
d.ellipse([700,470,744,512], fill=(255,190,200))
# other paw on counter
d.line([(414,620),(352,700)], fill=(238,150,62), width=50)
d.ellipse([316,672,392,732], fill=(246,164,72))

# coffee cup keeping him awake
d.rounded_rectangle([404, 640, 470, 712], 10, fill=(255,255,255))
d.rectangle([404,640,470,662], fill=(120,72,40))
d.arc([452,652,500,700], start=300, end=80, fill=(255,255,255), width=9)
for sx in (424, 448):
    d.arc([sx-10,596,sx+14,640], start=90, end=300, fill=(220,230,255), width=5)

# speech bubble
d.rounded_rectangle([600, 210, 968, 330], 34, fill=(255,255,255))
d.polygon([(640,318),(600,380),(700,330)], fill=(255,255,255))
d.text((784, 252), "Night shift again...", font=font(30), fill=(40,44,70), anchor="mm")
d.text((784, 298), "That'll be 3.50, human.", font=font(27), fill=(40,44,70), anchor="mm")

# caption strip
d.rectangle([0, 936, W, H], fill=(12,14,34))
d.text((512, 980), "CAT ON THE NIGHT SHIFT", font=font(46), fill=(255,220,130), anchor="mm")

out = Path(__file__).with_name("entry.png")
img.save(out, optimize=True)
print(out, out.stat().st_size)
