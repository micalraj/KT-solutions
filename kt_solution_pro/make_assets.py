"""
Creates the images and the showreel video used by the website.
Run once:  pip install pillow imageio-ffmpeg
           python make_assets.py
Output:    static/images/*.svg, static/images/poster.jpg, static/videos/showreel.mp4

To use your own photos or videos, just replace those files with your own
(keep the same file names) or change the paths in app.py.
"""
import math
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent / "static"
IMG, VID = ROOT / "images", ROOT / "videos"
IMG.mkdir(parents=True, exist_ok=True)
VID.mkdir(parents=True, exist_ok=True)

BG, CARD, LINE, INK, BUR, TINT = "#0c1230", "#141c4a", "#2a3678", "#eef1ff", "#6c63ff", "#2b3a8c"


def svg(name, label, inner, w=400, h=240):
    (IMG / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
        f'font-family="Arial,Helvetica,sans-serif"><rect width="{w}" height="{h}" fill="{BG}"/>{inner}</svg>',
        encoding="utf-8")


def card(x, y, w, h, fill=CARD, r=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{LINE}"/>'


def lines(x, y, n, w=120, gap=14, fill=LINE):
    return "".join(f'<rect x="{x}" y="{y + i * gap}" width="{w - (i % 3) * 22}" height="7" rx="3.5" fill="{fill}"/>' for i in range(n))


# 1 inventory and billing
rows = "".join(f'<rect x="60" y="{80 + i * 28}" width="150" height="8" rx="4" fill="{LINE}"/>'
               f'<rect x="230" y="{80 + i * 28}" width="40" height="8" rx="4" fill="{INK}"/>'
               f'<rect x="290" y="{76 + i * 28}" width="50" height="16" rx="8" fill="{BUR if i == 2 else TINT}"/>' for i in range(5))
svg("inventory-billing", "Inventory and billing screen",
    card(40, 28, 320, 190) + f'<rect x="40" y="28" width="320" height="34" rx="12" fill="{BUR}"/>'
    f'<rect x="60" y="41" width="90" height="8" rx="4" fill="{CARD}"/>' + rows)

# 2 CRM
cols = ""
for i, (x, n) in enumerate([(26, 3), (146, 2), (266, 1)]):
    cols += card(x, 30, 108, 180) + f'<rect x="{x + 12}" y="42" width="60" height="8" rx="4" fill="{BUR if i == 2 else INK}"/>'
    for j in range(n):
        cols += (f'<rect x="{x + 10}" y="{66 + j * 48}" width="88" height="40" rx="8" fill="{BUR if i == 2 else BG}"/>'
                 f'<rect x="{x + 18}" y="{76 + j * 48}" width="56" height="6" rx="3" fill="{CARD if i == 2 else INK}"/>'
                 f'<rect x="{x + 18}" y="{88 + j * 48}" width="38" height="6" rx="3" fill="{TINT if i == 2 else LINE}"/>')
svg("sales-crm", "Sales pipeline board", cols)

# 3 website
svg("business-website", "Website on a browser window",
    card(34, 24, 332, 192) + f'<rect x="34" y="24" width="332" height="26" rx="12" fill="{LINE}"/>'
    + "".join(f'<circle cx="{52 + i * 14}" cy="37" r="4" fill="{BUR if i == 0 else CARD}"/>' for i in range(3))
    + f'<rect x="48" y="60" width="304" height="76" rx="8" fill="{BUR}"/>'
    f'<rect x="64" y="78" width="130" height="10" rx="5" fill="{CARD}"/><rect x="64" y="96" width="90" height="7" rx="3.5" fill="{TINT}"/>'
    f'<rect x="64" y="112" width="60" height="14" rx="7" fill="{CARD}"/>'
    + "".join(f'<rect x="{48 + i * 104}" y="148" width="96" height="56" rx="8" fill="{BG}"/>{lines(58 + i * 104, 160, 3, 70, 12)}' for i in range(3)))

# 4 automation
nodes = ""
for i, label in enumerate(["Start", "Check", "Send", "Done"]):
    x = 24 + i * 92
    nodes += (f'<rect x="{x}" y="92" width="72" height="56" rx="12" fill="{BUR if i in (1, 3) else CARD}" stroke="{LINE}"/>'
              f'<text x="{x + 36}" y="125" text-anchor="middle" font-size="14" font-weight="700" fill="{CARD if i in (1, 3) else INK}">{label}</text>')
    if i < 3:
        nodes += f'<path d="M{x + 76} 120 h12" stroke="{INK}" stroke-width="2.5"/><path d="M{x + 84} 114 l6 6 l-6 6" fill="none" stroke="{INK}" stroke-width="2.5"/>'
svg("payment-reminders", "Automated workflow steps",
    nodes + f'<rect x="24" y="176" width="352" height="8" rx="4" fill="{LINE}"/><rect x="24" y="176" width="240" height="8" rx="4" fill="{BUR}"/>')

# 5 AI
svg("ask-your-data", "Chat with an AI assistant",
    f'<rect x="40" y="36" width="210" height="52" rx="16" fill="{CARD}" stroke="{LINE}"/>{lines(56, 52, 2, 160, 16)}'
    f'<rect x="150" y="104" width="210" height="52" rx="16" fill="{BUR}"/>{lines(166, 120, 2, 160, 16, TINT)}'
    f'<rect x="40" y="172" width="150" height="36" rx="16" fill="{CARD}" stroke="{LINE}"/>{lines(56, 186, 1, 110)}'
    f'<path d="M334 36 l7 18 l18 7 l-18 7 l-7 18 l-7 -18 l-18 -7 l18 -7z" fill="{BUR}"/>')

# 6 MIS dashboard
vals = [60, 85, 70, 110, 95, 135]
bars = "".join(f'<rect x="{60 + i * 42}" y="{200 - v}" width="28" height="{v}" rx="5" fill="{BUR if i == 5 else INK}"/>' for i, v in enumerate(vals))
kp = "".join(f'<rect x="{40 + i * 112}" y="26" width="100" height="40" rx="10" fill="{BUR if i == 2 else CARD}" stroke="{LINE}"/>'
             f'<rect x="{52 + i * 112}" y="36" width="44" height="6" rx="3" fill="{TINT if i == 2 else LINE}"/>'
             f'<rect x="{52 + i * 112}" y="48" width="64" height="10" rx="5" fill="{CARD if i == 2 else INK}"/>' for i in range(3))
svg("mis-dashboard", "Sales dashboard with chart", kp + card(40, 78, 320, 138) + bars)

# 7 GST and accounts
svg("gst-accounts", "Invoice with GST",
    card(110, 20, 180, 204) + f'<rect x="110" y="20" width="180" height="40" rx="12" fill="{BUR}"/>'
    f'<text x="130" y="47" font-size="16" font-weight="700" fill="{CARD}">Invoice</text>' + lines(128, 80, 4, 140, 16)
    + f'<line x1="128" y1="150" x2="272" y2="150" stroke="{LINE}"/>'
    f'<text x="128" y="180" font-size="13" fill="{INK}">GST 18%</text><text x="272" y="180" font-size="18" font-weight="700" text-anchor="end" fill="{BUR}">₹ 18,000</text>'
    f'<circle cx="318" cy="60" r="30" fill="{BUR}"/><text x="318" y="68" font-size="22" font-weight="700" text-anchor="middle" fill="{CARD}">%</text>'
    f'<circle cx="82" cy="190" r="22" fill="{INK}"/><text x="82" y="198" font-size="22" font-weight="700" text-anchor="middle" fill="{CARD}">₹</text>')

# about (wide)
svg("about", "Laptop showing business dashboard",
    f'<rect x="90" y="40" width="380" height="236" rx="16" fill="{INK}"/><rect x="102" y="52" width="356" height="212" rx="8" fill="{CARD}"/>'
    f'<path d="M50 292 h460 l-24 22 h-412z" fill="{LINE}"/>'
    + "".join(f'<rect x="{116 + i * 112}" y="66" width="100" height="44" rx="8" fill="{BUR if i == 1 else BG}"/>'
              f'<rect x="{128 + i * 112}" y="78" width="46" height="7" rx="3.5" fill="{TINT if i == 1 else LINE}"/>'
              f'<rect x="{128 + i * 112}" y="92" width="64" height="10" rx="5" fill="{CARD if i == 1 else INK}"/>' for i in range(3))
    + "".join(f'<rect x="{126 + i * 46}" y="{250 - v}" width="30" height="{v}" rx="5" fill="{BUR if i == 6 else INK}"/>' for i, v in enumerate([40, 62, 50, 84, 70, 100, 124]))
    + f'<rect x="440" y="150" width="110" height="60" rx="12" fill="{BUR}"/><text x="495" y="187" font-size="22" font-weight="700" text-anchor="middle" fill="{CARD}">+24%</text>'
    + f'<circle cx="50" cy="90" r="26" fill="{TINT}"/><text x="50" y="99" font-size="24" font-weight="700" text-anchor="middle" fill="{BUR}">&lt;/&gt;</text>',
    w=560, h=330)

# ------------------------------------------------------------------ video
W, H, FPS = 960, 540, 24
SCENES = [("KT Solution", "Kairox Tech Solution"), ("Software development", "Custom software built around your team"),
          ("CRM system", "Every lead and customer in one place"), ("Website development", "Fast websites that bring in enquiries"),
          ("Automation", "Less manual work, fewer mistakes"), ("AI integration", "Smart assistants inside your tools"),
          ("MIS and data analytics", "Reports and dashboards you can decide from"),
          ("Accounting and compliance", "Tally Prime, GST and tax filings on time"),
          ("Let's build together", "KT Solution")]
DUR = 1.5
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(p, s):
    try:
        return ImageFont.truetype(p, s)
    except OSError:
        return ImageFont.load_default()


F1, F2 = font(FB, 52), font(FR, 26)
ease = lambda p: 1 - (1 - min(1, max(0, p))) ** 3
mix = lambda a, b, t: tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
C_BG, C_INK, C_BUR, C_TINT, C_MUT = rgb("#eef3fb"), rgb("#eef1ff"), rgb("#6c63ff"), rgb("#2b3a8c"), rgb("#3f4a66")


def frame(t):
    i = min(int(t / DUR), len(SCENES) - 1)
    p = (t - i * DUR) / DUR
    im = Image.new("RGB", (W, H), C_BG)
    d = ImageDraw.Draw(im)
    cx, cy = 720, 270
    for k in range(4):
        r = (70 + k * 48) * (0.6 + 0.4 * ease(p * 2))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=mix(C_BG, C_BUR, 0.18 + 0.1 * k) if k else None, width=3,
                  fill=C_BUR if k == 0 else None)
    for b in range(7):
        h = 30 + 90 * abs(math.sin(t * 2 + b * 0.8)) * ease(p * 3)
        d.rounded_rectangle([600 + b * 34, 440 - h, 622 + b * 34, 440], 6, fill=C_INK if b % 3 else C_BUR)
    title, sub = SCENES[i]
    a = ease(p * 4)
    x = 70 - 50 * (1 - a)
    d.text((x, 190), title, font=F1, fill=mix(C_BG, C_INK, a))
    d.text((x, 262), sub, font=F2, fill=mix(C_BG, C_MUT, ease(p * 3 - 0.3)))
    d.rounded_rectangle([70, 470, 70 + 300 * (t / (DUR * len(SCENES))), 476], 3, fill=C_BUR)
    d.text((70, 60), "KT", font=F1, fill=C_BUR)
    return im


total = int(DUR * len(SCENES) * FPS)
frame(0.85).save(IMG / "poster.jpg", quality=88)

ffmpeg = shutil.which("ffmpeg")
if not ffmpeg:
    import imageio_ffmpeg
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
proc = subprocess.Popen([ffmpeg, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                         "-crf", "24", str(VID / "showreel.mp4")], stdin=subprocess.PIPE)
for n in range(total):
    proc.stdin.write(frame(n / FPS).tobytes())
proc.stdin.close()
proc.wait()
print("Done. Images and video are in the static folder.")
