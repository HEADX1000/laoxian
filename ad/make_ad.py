from PIL import Image, ImageDraw, ImageFont
import sys
SRC, OUT = sys.argv[1], sys.argv[2]
F = "/tmp/claude-0/s/074658532694/scratchpad/fonts/"
ANTON = F+"anton_1.ttf"; POP_M = F+"poppins_2.ttf"; POP_SB = F+"poppins_3.ttf"; POP_R = F+"poppins_1.ttf"
GOLD = (224, 184, 79); WHITE = (255, 255, 255); GREY = (190, 190, 190)

base = Image.open(SRC).convert("RGB"); W, H = base.size   # work at original resolution
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))

# --- bottom gradient panel (starts ~52%, eased, max alpha 185) ---
g = Image.new("L", (1, H), 0); gp = g.load(); y0 = int(H*0.47)
for y in range(y0, H):
    t = (y-y0)/(H-y0); gp[0, y] = int(185 * min(1, (t**1.15)*1.9))
alpha = g.resize((W, H))
ov.paste(Image.new("RGBA", (W, H), (8, 8, 8, 255)), (0, 0), alpha)
d = ImageDraw.Draw(ov)

def spaced(x, y, text, font, fill, track):  # letterspaced text, returns right edge
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill); x += d.textlength(ch, font=font) + track
    return x

X = 60  # left edge aligned with the logo
# 1) product name (support)
f_name = ImageFont.truetype(POP_SB, 50)
spaced(X, 1100, "RAUL SHIM RINGS", f_name, WHITE+(255,), 50*0.10)
# 2) price lockup (hero): label + sale price + struck old price
f_lab = ImageFont.truetype(POP_M, 38)
d.text((X, 1182), "Starting at", font=f_lab, fill=WHITE+(235,))
f_rs = ImageFont.truetype(ANTON, 250)
price_y = 1215
d.text((X, price_y), "₹1,100", font=f_rs, fill=GOLD+(255,))
x_end = X + d.textlength("₹1,100", font=f_rs)
bb = d.textbbox((X, price_y), "₹1,100", font=f_rs)
base_y = d.textbbox((X, price_y), "100", font=f_rs)[3]   # baseline of the digits (ignores comma descender)
f_old = ImageFont.truetype(POP_M, 74)
old = "₹2,500"; ox = x_end + 44
ob = d.textbbox((0, 0), old, font=f_old)
oy = base_y - ob[3] - 6
d.text((ox, oy), old, font=f_old, fill=GREY+(200,))
mid = oy + (ob[1]+ob[3])/2 + 2
d.line([(ox-6, mid), (ox + d.textlength(old, font=f_old) + 6, mid)], fill=GREY+(235,), width=5)

out = Image.alpha_composite(base.convert("RGBA"), ov).convert("RGB")
out.save(OUT, quality=95) if OUT.lower().endswith("jpg") else out.save(OUT)
print("saved", OUT, out.size, "price bbox", bb, "ends y", base_y)
