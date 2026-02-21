from PIL import Image, ImageDraw, ImageFont
import random
import math

W, H = 1080, 1920

# Colors
BG_TOP = (8, 18, 42)
BG_MID = (16, 42, 82)
BG_BOT = (35, 85, 140)
ICE_LIGHT = (126, 200, 227)
ICE_PALE = (197, 232, 247)
PURPLE = (139, 95, 191)
GOLD = (212, 168, 67)
WHITE = (255, 255, 255)

FONT_DIR = '/usr/share/fonts/truetype/google-fonts/'

def load_font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

f_title      = load_font('Poppins-Bold.ttf', 120)
f_age        = load_font('Poppins-Bold.ttf', 58)
f_invite     = load_font('Poppins-Medium.ttf', 40)
f_label      = load_font('Poppins-Bold.ttf', 28)
f_detail_b   = load_font('Poppins-Bold.ttf', 38)
f_detail     = load_font('Poppins-Regular.ttf', 32)
f_detail_sm  = load_font('Poppins-Light.ttf', 30)
f_parking_b  = load_font('Poppins-Bold.ttf', 30)
f_cta        = load_font('Poppins-Bold.ttf', 36)
f_cta_sub    = load_font('Poppins-Medium.ttf', 28)
f_deadline   = load_font('Poppins-Bold.ttf', 34)

# =============================================
# HELPERS
# =============================================
def lerp_color(c1, c2, t):
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))

def draw_gradient(draw, w, h, c_top, c_mid, c_bot):
    for y in range(h):
        ratio = y / h
        if ratio < 0.45:
            c = lerp_color(c_top, c_mid, ratio / 0.45)
        else:
            c = lerp_color(c_mid, c_bot, (ratio - 0.45) / 0.55)
        draw.line([(0, y), (w, y)], fill=c)

def draw_snowflake(draw, cx, cy, size, color, width=2):
    """Draw a geometric 6-point snowflake"""
    for i in range(6):
        angle = math.radians(i * 60)
        ex = cx + size * math.cos(angle)
        ey = cy + size * math.sin(angle)
        draw.line([(cx, cy), (ex, ey)], fill=color, width=width)
        # Small branches
        branch_len = size * 0.35
        for sign in [-1, 1]:
            bx = cx + size * 0.6 * math.cos(angle)
            by = cy + size * 0.6 * math.sin(angle)
            ba = angle + sign * math.radians(45)
            bex = bx + branch_len * math.cos(ba)
            bey = by + branch_len * math.sin(ba)
            draw.line([(bx, by), (bex, bey)], fill=color, width=max(1, width - 1))

def draw_diamond(draw, cx, cy, size, color):
    """Draw a small diamond shape"""
    pts = [(cx, cy - size), (cx + size, cy), (cx, cy + size), (cx - size, cy)]
    draw.polygon(pts, fill=color)

def center_text(draw, y, text, font, fill):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    x = (W - tw) // 2
    draw.text((x, y), text, fill=fill, font=font)
    return tw, bbox[3] - bbox[1]

def rounded_rect(draw, x1, y1, x2, y2, r, fill, outline=None):
    draw.rounded_rectangle([x1, y1, x2, y2], radius=r, fill=fill, outline=outline)

# =============================================
# CREATE IMAGE
# =============================================
img = Image.new('RGB', (W, H), BG_TOP)
draw = ImageDraw.Draw(img)

# Gradient background
draw_gradient(draw, W, H, BG_TOP, BG_MID, BG_BOT)

# Soft glow circles (subtle aurora)
glow_img = Image.new('RGB', (W, H), (0, 0, 0))
glow_draw = ImageDraw.Draw(glow_img)

for radius in range(350, 0, -2):
    a = 5 * (radius / 350)
    c = lerp_color((0, 0, 0), (139, 95, 191), a / 255)
    glow_draw.ellipse([180 - radius, 180 - radius, 180 + radius, 180 + radius], fill=c)

for radius in range(400, 0, -2):
    a = 4 * (radius / 400)
    c = lerp_color((0, 0, 0), (80, 160, 210), a / 255)
    glow_draw.ellipse([850 - radius, 120 - radius, 850 + radius, 120 + radius], fill=c)

# Blend glow with background using screen-like blend
from PIL import ImageChops
img = ImageChops.add(img, glow_img)
draw = ImageDraw.Draw(img)

# =============================================
# SNOWFLAKES (scattered)
# =============================================
random.seed(42)

# Background snowflakes (very subtle)
for _ in range(30):
    sx = random.randint(30, W - 30)
    sy = random.randint(30, H - 30)
    size = random.randint(8, 22)
    alpha = random.randint(12, 35)
    bg_at_y = lerp_color(BG_TOP, BG_BOT, sy / H)
    color = lerp_color(bg_at_y, ICE_PALE, alpha / 255)
    draw_snowflake(draw, sx, sy, size, color, width=1)

# Medium decorative snowflakes
positions = [
    (90, 300, 40), (960, 200, 35), (70, 900, 30),
    (990, 850, 28), (130, 1500, 32), (950, 1550, 38),
    (540, 80, 25), (50, 1800, 22), (1020, 1800, 26)
]
for sx, sy, size in positions:
    bg_at_y = lerp_color(BG_TOP, BG_BOT, sy / H)
    color = lerp_color(bg_at_y, ICE_PALE, 0.15)
    draw_snowflake(draw, sx, sy, size, color, width=2)

# Small diamond sparkles
for _ in range(20):
    dx = random.randint(20, W - 20)
    dy = random.randint(20, H - 20)
    ds = random.randint(2, 5)
    bg_at_y = lerp_color(BG_TOP, BG_BOT, dy / H)
    dc = lerp_color(bg_at_y, WHITE, random.uniform(0.08, 0.2))
    draw_diamond(draw, dx, dy, ds, dc)

# =============================================
# CONTENT
# =============================================
cy = 300

# Tag: TEMA FROZEN
tag_text = 'TEMA FROZEN'
bbox = draw.textbbox((0, 0), tag_text, font=f_label)
tw = bbox[2] - bbox[0]
th = bbox[3] - bbox[1]
tag_x = (W - tw) // 2
pad_x, pad_y = 40, 14

# Snowflake icons beside tag
tag_left = tag_x - pad_x
tag_right = tag_x + tw + pad_x

bg_here = lerp_color(BG_TOP, BG_MID, cy / H)
tag_bg = lerp_color(bg_here, WHITE, 0.1)
tag_border = lerp_color(bg_here, WHITE, 0.2)

rounded_rect(draw, tag_left, cy - pad_y, tag_right, cy + th + pad_y, 25, tag_bg, tag_border)
draw.text((tag_x, cy), tag_text, fill=ICE_PALE, font=f_label)

# Small snowflakes beside tag
draw_snowflake(draw, tag_left - 30, cy + th // 2, 12, lerp_color(bg_here, ICE_PALE, 0.4), 1)
draw_snowflake(draw, tag_right + 30, cy + th // 2, 12, lerp_color(bg_here, ICE_PALE, 0.4), 1)

cy += th + 70

# "Venha comemorar comigo!"
inv_color = lerp_color(lerp_color(BG_TOP, BG_MID, cy / H), WHITE, 0.82)
center_text(draw, cy, 'Venha comemorar comigo!', f_invite, inv_color)
cy += 80

# Nome do aniversariante
# Glow effect
for offset in range(10, 0, -1):
    glow_alpha = 0.06 * (offset / 10)
    bg_here = lerp_color(BG_TOP, BG_MID, cy / H)
    gc = lerp_color(bg_here, ICE_LIGHT, glow_alpha * 3)
    center_text(draw, cy + offset, '[NOME]', f_title, gc)

center_text(draw, cy, '[NOME]', f_title, WHITE)
cy += 140

# "faz [IDADE] Anos"
center_text(draw, cy, 'faz [IDADE] Anos', f_age, GOLD)
cy += 110

# Decorative divider
div_bg = lerp_color(BG_MID, BG_BOT, cy / H)
div_c = lerp_color(div_bg, ICE_PALE, 0.2)
draw.line([(W // 2 - 180, cy), (W // 2 - 20, cy)], fill=div_c, width=2)
draw.line([(W // 2 + 20, cy), (W // 2 + 180, cy)], fill=div_c, width=2)
draw_snowflake(draw, W // 2, cy, 14, lerp_color(div_bg, ICE_PALE, 0.35), 2)
cy += 55

# =============================================
# DETAIL CARDS
# =============================================
margin = 80
cw = W - margin * 2

def detail_card(y, icon_label, lines, bold_indices=None):
    if bold_indices is None:
        bold_indices = []
    lh = 50
    pad = 28
    ch = pad * 2 + len(lines) * lh

    bg_here = lerp_color(BG_MID, BG_BOT, y / H)
    card_fill = lerp_color(bg_here, WHITE, 0.1)
    card_outline = lerp_color(bg_here, WHITE, 0.18)

    rounded_rect(draw, margin, y, margin + cw, y + ch, 18, card_fill, card_outline)

    # Icon label (e.g. "DATA", "LOCAL")
    draw.text((margin + 26, y + pad), icon_label, fill=ICE_LIGHT, font=f_label)

    tx = margin + 26
    ty = y + pad + 42
    for i, line in enumerate(lines):
        if i in bold_indices:
            draw.text((tx, ty), line, fill=WHITE, font=f_detail_b)
        else:
            draw.text((tx, ty), line, fill=ICE_PALE, font=f_detail_sm)
        ty += lh

    return y + ch

# Date
cy = detail_card(cy, 'DATA', [
    '[DATA_EXTENSO], 00e0s [HORARIO]'
], bold_indices=[0])

cy += 18

# Location
cy = detail_card(cy, 'LOCAL', [
    '[NOME_DO_LOCAL] - [COMPLEMENTO_LOCAL]',,
    '[ENDERECO]',
    '[BAIRRO_CIDADE_UF]'
], bold_indices=[0])

cy += 18

# Parking notice
park_bg = lerp_color(lerp_color(BG_MID, BG_BOT, cy / H), GOLD, 0.12)
park_border = lerp_color(lerp_color(BG_MID, BG_BOT, cy / H), GOLD, 0.25)
park_h = 68

rounded_rect(draw, margin, cy, margin + cw, cy + park_h, 14, park_bg, park_border)

park_text = 'Estacionamento no local 00e9 pago'
bbox = draw.textbbox((0, 0), park_text, font=f_parking_b)
ptw = bbox[2] - bbox[0]
draw.text(((W - ptw) // 2, cy + (park_h - 34) // 2), park_text, fill=GOLD, font=f_parking_b)

cy += park_h + 55

# =============================================
# CTA SECTION
# =============================================
div_bg2 = lerp_color(BG_MID, BG_BOT, cy / H)
div_c2 = lerp_color(div_bg2, ICE_PALE, 0.18)
draw.line([(W // 2 - 160, cy), (W // 2 - 15, cy)], fill=div_c2, width=2)
draw.line([(W // 2 + 15, cy), (W // 2 + 160, cy)], fill=div_c2, width=2)
draw_snowflake(draw, W // 2, cy, 10, lerp_color(div_bg2, ICE_PALE, 0.3), 1)

cy += 50

center_text(draw, cy, 'Confirme sua presen\u00e7a', f_cta, WHITE)
cy += 55

sub_color = lerp_color(lerp_color(BG_MID, BG_BOT, cy / H), ICE_PALE, 0.55)
center_text(draw, cy, 'pelo link enviado junto a esta imagem', f_cta_sub, sub_color)
cy += 55

# Deadline badge
dl_text = 'Confirme at00e9 [DATA_LIMITE]'
bbox = draw.textbbox((0, 0), dl_text, font=f_deadline)
dtw = bbox[2] - bbox[0]
dth = bbox[3] - bbox[1]
dl_x = (W - dtw) // 2
dl_pad_x, dl_pad_y = 35, 16

dl_bg = lerp_color(lerp_color(BG_MID, BG_BOT, cy / H), GOLD, 0.12)
dl_border = lerp_color(lerp_color(BG_MID, BG_BOT, cy / H), GOLD, 0.3)

rounded_rect(draw,
    dl_x - dl_pad_x, cy - dl_pad_y,
    dl_x + dtw + dl_pad_x, cy + dth + dl_pad_y,
    14, dl_bg, dl_border
)
draw.text((dl_x, cy), dl_text, fill=GOLD, font=f_deadline)

# =============================================
# SAVE
# =============================================
output_path = '/home/claude/convite.png'
img.save(output_path, 'PNG', quality=95)
print(f'Saved: {output_path} ({W}x{H})')
