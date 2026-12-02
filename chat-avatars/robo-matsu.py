import sys
from PIL import Image, ImageDraw, ImageFont
K = 4
W = 512 * K
def s(*v): return [x * K for x in v]
BG, HEAD, LINE = (168, 204, 240), (226, 230, 236), (38, 44, 56)
PANEL, GLOW, SHADE = (28, 33, 46), (100, 225, 255), (196, 202, 212)
im = Image.new("RGB", (W, W), BG)
d = ImageDraw.Draw(im)
# アンテナ・耳・頭
d.line(s(256, 56, 256, 108), fill=LINE, width=10 * K)
d.ellipse(s(240, 34, 272, 66), fill=(255, 190, 60), outline=LINE, width=6 * K)
for x0 in (84, 402):
    d.rounded_rectangle(s(x0, 180, x0 + 26, 270), radius=10 * K, fill=HEAD, outline=LINE, width=6 * K)
d.rounded_rectangle(s(104, 104, 408, 424), radius=64 * K, fill=HEAD, outline=LINE, width=9 * K)
# ゴーグル（横長の表示パネル）に「松」
d.rounded_rectangle(s(122, 136, 390, 290), radius=30 * K, fill=PANEL, outline=LINE, width=7 * K)
font = ImageFont.truetype("/System/Library/Fonts/ヒラギノ角ゴシック W8.ttc", 132 * K)
d.text((256 * K, 214 * K), "松", font=font, fill=GLOW, anchor="mm")
# ゴーグルの光沢
d.line(s(146, 158, 186, 158), fill=(70, 80, 100), width=5 * K)
# 口: 金属のあご当てと縦の通気スリット
d.polygon(s(176, 318, 336, 318, 312, 396, 200, 396), fill=SHADE, outline=LINE, width=7 * K)
for x in (218, 238, 258, 278, 298):
    d.rounded_rectangle(s(x - 5, 334, x + 5, 380), radius=4 * K, fill=LINE)
# 頬のパネル線
d.line(s(140, 304, 176, 318), fill=LINE, width=6 * K)
d.line(s(372, 304, 336, 318), fill=LINE, width=6 * K)
im.resize((512, 512), Image.LANCZOS).save(sys.argv[1], optimize=True)
im = Image.open(sys.argv[1]).convert("RGBA")
mask = Image.new("L", (512, 512), 0); ImageDraw.Draw(mask).ellipse((0, 0, 511, 511), fill=255)
bg = Image.new("RGBA", (512, 512), (255, 255, 255, 255)); bg.paste(im, mask=mask)
bg.resize((96, 96), Image.LANCZOS).save(sys.argv[2])
