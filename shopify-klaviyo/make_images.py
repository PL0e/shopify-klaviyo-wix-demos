"""Draws simple, clean product mockups (1200x1200 PNG) for the Mareva Skin demo store."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = "C:/Windows/Fonts/"
def font(n, s):
    for name in n:
        try: return ImageFont.truetype(F + name, s)
        except OSError: pass
    return ImageFont.load_default()
BRAND = font(["georgiab.ttf", "georgia.ttf"], 46); NAME = font(["segoeui.ttf", "arial.ttf"], 34); SMALL = font(["segoeui.ttf", "arial.ttf"], 26)
P = [  # handle, line1, line2, size, background, bottle colour, cap colour, shape
 ("gentle-gel-cleanser", "Gentle Gel", "Cleanser", "150 ml", "#EAF2EE", "#FFFFFF", "#7FA894", "tube"),
 ("vitamin-c-brightening-serum", "Vitamin C", "Brightening Serum", "30 ml", "#FBEFD9", "#F2B34B", "#2F2A26", "dropper"),
 ("hydra-barrier-moisturizer", "Hydra Barrier", "Moisturizer", "50 ml", "#E6EEF7", "#FFFFFF", "#6C8FB5", "jar"),
 ("daily-mineral-sunscreen-spf-50", "Daily Mineral", "Sunscreen SPF 50", "50 ml", "#FFF4E6", "#FFFFFF", "#E58B3A", "tube"),
 ("overnight-repair-mask", "Overnight", "Repair Mask", "75 ml", "#ECE8F5", "#3E3557", "#B9A8E0", "jar"),
]
def product(draw, cx, base, col, cap, shape, l1, l2, size, scale=1.0):
    s = scale
    if shape == "tube":
        w, h = 230*s, 560*s; x0, y0 = cx-w/2, base-h
        draw.rounded_rectangle([x0, y0+40*s, x0+w, base], 40*s, fill=col, outline="#D9D9D9", width=3)
        draw.rectangle([x0+20*s, y0, x0+w-20*s, y0+55*s], fill=col, outline="#D9D9D9", width=3)
        draw.rounded_rectangle([cx-75*s, base-10*s, cx+75*s, base+70*s], 16*s, fill=cap)
        ty = y0 + 150*s
    elif shape == "dropper":
        w, h = 220*s, 380*s; x0, y0 = cx-w/2, base-h
        draw.rounded_rectangle([x0, y0, x0+w, base], 34*s, fill=col)
        draw.rounded_rectangle([cx-55*s, y0-110*s, cx+55*s, y0+10*s], 14*s, fill=cap)
        draw.ellipse([cx-45*s, y0-190*s, cx+45*s, y0-90*s], fill=cap)
        ty = y0 + 60*s
    else:  # jar
        w, h = 380*s, 250*s; x0, y0 = cx-w/2, base-h
        draw.rounded_rectangle([x0, y0, x0+w, base], 30*s, fill=col, outline="#D9D9D9", width=3)
        draw.rounded_rectangle([x0-10*s, y0-90*s, x0+w+10*s, y0+5*s], 20*s, fill=cap)
        ty = y0 + 45*s
    dark = col in ("#3E3557",) or col == "#F2B34B"
    tc = "#FFFFFF" if col == "#3E3557" else "#2F2A26"
    maxw = (w if shape != "jar" else w) - 40*s
    for txt, fnames, fs, dy in (("MAREVA", ["georgiab.ttf"], 46, 0), (l1, ["segoeui.ttf"], 34, 70), (l2, ["segoeui.ttf"], 34, 112), (size, ["segoeui.ttf"], 26, 175)):
        size_px = int(fs*s)
        f = font(fnames, size_px)
        while draw.textlength(txt, font=f) > maxw and size_px > 10:
            size_px -= 1; f = font(fnames, size_px)
        draw.text((cx, ty+dy*s), txt, font=f, fill=tc, anchor="mt")
def shadow(img, box):
    sh = Image.new("L", img.size, 0); ImageDraw.Draw(sh).ellipse(box, fill=70)
    img.paste(Image.new("RGB", img.size, "#000000"), mask=sh.filter(ImageFilter.GaussianBlur(25)).point(lambda v: v*0.35))
for h, l1, l2, size, bg, col, cap, shape in P:
    img = Image.new("RGB", (1200, 1200), bg); shadow(img, (330, 1000, 870, 1090))
    d = ImageDraw.Draw(img); product(d, 600, 1040 if shape != "tube" else 980, col, cap, shape, l1, l2, size, 1.4)
    img.save(f"images/{h}.png")
# bundle: cleanser, serum, sunscreen side by side
img = Image.new("RGB", (1200, 1200), "#F6EFE6"); shadow(img, (170, 930, 1030, 1010)); d = ImageDraw.Draw(img)
for (h, l1, l2, size, bg, col, cap, shape), cx in zip([P[0], P[1], P[3]], (330, 600, 870)):
    product(d, cx, 960, col, cap, shape, l1, l2, size, 0.85)
d.text((600, 150), "MAREVA", font=font(["georgiab.ttf"], 64), fill="#2F2A26", anchor="mt")
d.text((600, 235), "Morning Routine Bundle", font=font(["segoeui.ttf"], 44), fill="#2F2A26", anchor="mt")
d.text((600, 300), "Cleanse  ·  Brighten  ·  Protect", font=SMALL, fill="#6B625A", anchor="mt")
img.save("images/morning-routine-bundle.png")
print("ok")
