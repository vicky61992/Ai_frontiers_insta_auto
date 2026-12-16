"""Reusable 'explainer duo' renderer: two cartoon mascots + whiteboard with tabs + speech bubbles."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FD = '/usr/share/fonts/opentype/inter/'
def F(sz, w='ExtraBold'): return ImageFont.truetype(FD + ('InterDisplay-Black.otf' if w == 'Black' else f'Inter-{w}.otf'), sz)

BG_YELLOW = (247, 196, 83)
BG_BLUE = (138, 206, 224)
NAVY = (20, 30, 55)
WHITE = (255, 255, 255)
RED = (224, 70, 60)
GREEN = (50, 170, 90)
BLUE = (40, 110, 190)
SKIN = (250, 215, 180)
GOLD = (247, 186, 46)

def clamp(x, a=0, b=1): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eob(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def rrect(d, box, r, fill=None, outline=None, width=0):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def ctext(d, pos, s, font, fill, anchor='mm'):
    d.text(pos, s, font=font, fill=fill, anchor=anchor)

# ---------- characters ----------
def draw_student(im, cx, baseY, talk_phase=0.0, raise_hand=0.0):
    """Red-hoodie student character. baseY = feet y. talk_phase in [0,1] bobs slightly."""
    d = ImageDraw.Draw(im, 'RGBA')
    bob = 6 * math.sin(talk_phase * 2 * math.pi)
    headY = baseY - 430 + bob
    # body (hoodie)
    rrect(d, [cx - 95, headY + 110, cx + 95, headY + 430], 55, fill=RED)
    # pocket
    rrect(d, [cx - 55, headY + 300, cx + 55, headY + 390], 20, fill=(190, 50, 42))
    # arms
    armL_y = headY + 160 - raise_hand * 140
    armR_y = headY + 160
    d.ellipse([cx - 150, armL_y, cx - 70, armL_y + 90], fill=RED)
    d.ellipse([cx + 70, armR_y, cx + 150, armR_y + 90], fill=RED)
    # hands
    d.ellipse([cx - 140, armL_y - 20 if raise_hand else armL_y + 60, cx - 90, (armL_y - 20 if raise_hand else armL_y + 60) + 50], fill=SKIN)
    d.ellipse([cx + 90, armR_y + 60, cx + 140, armR_y + 110], fill=SKIN)
    # neck + head
    d.rectangle([cx - 25, headY + 90, cx + 25, headY + 130], fill=SKIN)
    d.ellipse([cx - 95, headY, cx + 95, headY + 190], fill=SKIN)
    # hair
    d.pieslice([cx - 100, headY - 25, cx + 100, headY + 140], 180, 360, fill=(35, 25, 20))
    d.ellipse([cx - 100, headY - 10, cx - 40, headY + 70], fill=(35, 25, 20))
    d.ellipse([cx + 40, headY - 10, cx + 100, headY + 70], fill=(35, 25, 20))
    # eyes
    eyey = headY + 95
    d.ellipse([cx - 45, eyey, cx - 25, eyey + 22], fill=NAVY)
    d.ellipse([cx + 25, eyey, cx + 45, eyey + 22], fill=NAVY)
    # mouth (talk animation)
    mo = 4 + 8 * abs(math.sin(talk_phase * 10))
    d.ellipse([cx - 18, headY + 140, cx + 18, headY + 140 + mo], fill=(150, 60, 55))
    return (cx, headY) if not raise_hand else (cx, armL_y - 30)

def draw_teacher(im, cx, baseY, talk_phase=0.0, gesture=0.0):
    """Glasses+beard teacher, cream coat w/ green sleeves."""
    d = ImageDraw.Draw(im, 'RGBA')
    bob = 5 * math.sin(talk_phase * 2 * math.pi + 1)
    headY = baseY - 440 + bob
    CREAM = (238, 232, 214)
    # body
    rrect(d, [cx - 100, headY + 115, cx + 100, headY + 440], 55, fill=CREAM)
    rrect(d, [cx - 14, headY + 115, cx + 14, headY + 300], 10, fill=RED)  # tie-ish strip
    # sleeves (green)
    gest = gesture * 130
    d.ellipse([cx - 160, headY + 165 - gest, cx - 75, headY + 255 - gest], fill=GREEN)
    d.ellipse([cx + 75, headY + 165, cx + 160, headY + 255], fill=GREEN)
    d.ellipse([cx - 150, (headY + 150 - gest) if gesture else headY + 235, cx - 95, (headY + 150 - gest) + 55 if gesture else headY + 290], fill=SKIN)
    d.ellipse([cx + 95, headY + 235, cx + 150, headY + 290], fill=SKIN)
    # neck + head
    d.rectangle([cx - 25, headY + 95, cx + 25, headY + 135], fill=SKIN)
    d.ellipse([cx - 92, headY, cx + 92, headY + 185], fill=SKIN)
    # hair (short, receding) + beard
    d.pieslice([cx - 95, headY - 20, cx + 95, headY + 100], 190, 350, fill=(30, 28, 26))
    d.pieslice([cx - 90, headY + 90, cx + 90, headY + 230], 10, 170, fill=(40, 35, 30))
    d.ellipse([cx - 60, headY + 60, cx + 60, headY + 150], fill=SKIN)  # face patch over beard top
    # glasses
    gy = headY + 90
    d.rectangle([cx - 55, gy, cx - 15, gy + 32], outline=NAVY, width=5)
    d.rectangle([cx + 15, gy, cx + 55, gy + 32], outline=NAVY, width=5)
    d.line([(cx - 15, gy + 16), (cx + 15, gy + 16)], fill=NAVY, width=5)
    # mouth
    mo = 3 + 7 * abs(math.sin(talk_phase * 10 + 1))
    d.ellipse([cx - 14, headY + 150, cx + 14, headY + 150 + mo], fill=(150, 90, 70))
    return (cx, headY) if not gesture else (cx, headY + 150 - gest - 40)

def speech_bubble(im, tipX, tipY, text, font, w=160, h=100, fill=WHITE, textcol=NAVY):
    d = ImageDraw.Draw(im, 'RGBA')
    bx0, by0 = tipX - w / 2, tipY - h - 30
    bx1, by1 = tipX + w / 2, tipY - 30
    rrect(d, [bx0, by0, bx1, by1], 28, fill=fill, outline=(210, 210, 215), width=3)
    d.polygon([(tipX - 16, by1 - 4), (tipX + 16, by1 - 4), (tipX, by1 + 24)], fill=fill)
    ctext(d, ((bx0 + bx1) / 2, (by0 + by1) / 2), text, font, textcol)

def whiteboard(im, box, tabs, active_tab, tint=WHITE, border=NAVY):
    """box=[x0,y0,x1,y1]. Draws TV-like frame with tab bar + progress dots. Returns content rect (x0,y0,x1,y1)."""
    d = ImageDraw.Draw(im, 'RGBA')
    x0, y0, x1, y1 = box
    rrect(d, box, 26, fill=tint, outline=border, width=6)
    # tab bar
    tb_y0, tb_y1 = y0 + 18, y0 + 70
    tx = x0 + 18
    f = F(26, 'Bold')
    for i, name in enumerate(tabs):
        tw = d.textlength(name, font=f) + 30
        active = i == active_tab
        rrect(d, [tx, tb_y0, tx + tw, tb_y1], 16, fill=(GOLD if active else (235, 235, 240)))
        ctext(d, (tx + tw / 2, (tb_y0 + tb_y1) / 2), name, f, NAVY if active else (120, 120, 130))
        tx += tw + 10
    # progress dots bottom
    seg_y = y1 - 26
    cols = [RED, NAVY, BLUE]
    seg_w = (x1 - x0 - 40) / 3
    for i, c in enumerate(cols):
        rrect(d, [x0 + 20 + i * seg_w, seg_y, x0 + 20 + (i + 1) * seg_w - 8, seg_y + 10], 5, fill=c)
    return (x0 + 40, tb_y1 + 30, x1 - 40, y1 - 50)

# ---------- diagrams ----------
def diagram_object_edit(im, cont):
    """Original photo (sun+mountain) with sun circled -> arrow -> edited photo (sun recolored, mountain unchanged)."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    bw, bh = 300, 260
    lx = cx0 + 40
    rx = cx1 - 40 - bw

    def mini_photo(x, sun_fill):
        rrect(d, [x, midY - bh / 2, x + bw, midY + bh / 2], 18, fill=(214, 236, 248), outline=NAVY, width=4)
        d.polygon([(x + 20, midY + bh / 2 - 20), (x + 110, midY - 10), (x + 190, midY + bh / 2 - 20)], fill=(90, 140, 90))
        d.ellipse([x + bw - 110, midY - bh / 2 + 24, x + bw - 40, midY - bh / 2 + 94], fill=sun_fill)
        return x + bw - 75, midY - bh / 2 + 59

    sx, sy = mini_photo(lx, GOLD)
    d.ellipse([sx - 50, sy - 50, sx + 50, sy + 50], outline=RED, width=6)
    ctext(d, (lx + bw / 2, midY + bh / 2 + 34), 'ORIGINAL', F(26, 'Bold'), NAVY)

    ax0, ax1 = lx + bw + 20, rx - 20
    ay = midY
    d.line([(ax0, ay), (ax1 - 18, ay)], fill=NAVY, width=8)
    d.polygon([(ax1 - 18, ay - 16), (ax1 - 18, ay + 16), (ax1, ay)], fill=NAVY)

    mini_photo(rx, RED)
    ctext(d, (rx + bw / 2, midY + bh / 2 + 34), 'EDITED', F(26, 'Bold'), NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 30), 'Baaki sab waisa hi!', F(32, 'SemiBold'), GREEN)

def diagram_layers(im, cont):
    """Three fanned-out layer cards (BACKGROUND/OBJECT/TEXT) + a transparent checkerboard swatch."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midX = (cx0 + cx1) / 2 - 80
    midY = (cy0 + cy1) / 2 - 20
    cw, ch = 300, 180
    layers = [('BACKGROUND', (210, 230, 245), 0), ('OBJECT', (247, 206, 120), 46), ('TEXT', (235, 235, 240), 92)]
    for name, col, off in layers:
        bx0, by0 = midX - cw / 2 - off * 0.4, midY - ch / 2 - off
        rrect(d, [bx0, by0, bx0 + cw, by0 + ch], 20, fill=col, outline=NAVY, width=4)
        ctext(d, (bx0 + cw / 2, by0 + ch / 2), name, F(30, 'Bold'), NAVY)
    # transparent swatch (checkerboard) to the right
    tx0, ty0, tw, th = cx1 - 190, midY - 95, 150, 150
    sq = 25
    for row in range(int(th // sq) + 1):
        for col in range(int(tw // sq) + 1):
            x0 = tx0 + col * sq
            y0 = ty0 + row * sq
            fill = (235, 235, 240) if (row + col) % 2 == 0 else (255, 255, 255)
            d.rectangle([x0, y0, min(x0 + sq, tx0 + tw), min(y0 + sq, ty0 + th)], fill=fill)
    d.rectangle([tx0, ty0, tx0 + tw, ty0 + th], outline=NAVY, width=4)
    ctext(d, (tx0 + tw / 2, ty0 + th + 30), 'TRANSPARENT', F(24, 'Bold'), NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Ek hi tap mein, sab alag!', F(32, 'SemiBold'), BLUE)

def diagram_calculator_proof(im, cont):
    """Two mini-cards: person who learned the tool (green check, job safe) vs person who feared it (red cross, left behind)."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    cw, ch = 330, 300
    lx = cx0 + 30
    rx = cx1 - 30 - cw

    def card(x, label, sub, col, icon):
        rrect(d, [x, midY - ch / 2, x + cw, midY + ch / 2], 22, fill=(246, 246, 250), outline=NAVY, width=4)
        iy = midY - ch / 2 + 60
        if icon == 'check':
            d.ellipse([x + cw/2 - 55, iy - 55, x + cw/2 + 55, iy + 55], fill=col)
            d.line([(x + cw/2 - 26, iy), (x + cw/2 - 6, iy + 24)], fill=WHITE, width=12)
            d.line([(x + cw/2 - 6, iy + 24), (x + cw/2 + 34, iy - 22)], fill=WHITE, width=12)
        else:
            d.ellipse([x + cw/2 - 55, iy - 55, x + cw/2 + 55, iy + 55], fill=col)
            d.line([(x + cw/2 - 26, iy - 26), (x + cw/2 + 26, iy + 26)], fill=WHITE, width=12)
            d.line([(x + cw/2 - 26, iy + 26), (x + cw/2 + 26, iy - 26)], fill=WHITE, width=12)
        ctext(d, (x + cw/2, midY + 50), label, F(30, 'Bold'), NAVY)
        ctext(d, (x + cw/2, midY + 95), sub, F(24, 'SemiBold'), col)

    card(lx, 'Calculator seekha', 'JOB SAFE', GREEN, 'check')
    card(rx, 'Darta raha', 'PEECHE REH GAYA', RED, 'cross')
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'AI ke saath bhi wahi kahani!', F(32, 'SemiBold'), NAVY)

def diagram_tool_overload(im, cont):
    """Scattered small tool-icon chips raining around a confused '?' center -- visualizes overwhelm."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    cx = (cx0 + cx1) / 2
    cy = (cy0 + cy1) / 2 - 20
    names = ['GPT', 'Gemini', 'Claude', 'Sora', 'Grok', 'Nano']
    import random
    rnd = random.Random(7)
    positions = []
    for i, name in enumerate(names):
        ang = (i / len(names)) * 2 * math.pi
        r = 240
        x = cx + r * math.cos(ang) + rnd.randint(-20, 20)
        y = cy + r * 0.62 * math.sin(ang) + rnd.randint(-15, 15)
        positions.append((x, y, name))
    for x, y, name in positions:
        tw = d.textlength(name, font=F(24, 'Bold')) + 30
        rrect(d, [x - tw/2, y - 26, x + tw/2, y + 26], 16, fill=(235, 235, 240), outline=NAVY, width=3)
        ctext(d, (x, y), name, F(24, 'Bold'), NAVY)
    d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=RED)
    ctext(d, (cx, cy), '?', F(60, 'Black'), WHITE)
    ctext(d, (cx, cy1 - 20), 'Akela sab seekhna mushkil hai!', F(32, 'SemiBold'), RED)

def diagram_comment_cta(im, cont):
    """Big comment-bubble icon with 'AI' keyword + arrow to a DM icon."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    cx = (cx0 + cx1) / 2
    cy = (cy0 + cy1) / 2 - 20
    bw, bh = 280, 180
    rrect(d, [cx - 220 - bw/2, cy - bh/2, cx - 220 + bw/2, cy + bh/2], 30, fill=WHITE, outline=NAVY, width=5)
    d.polygon([(cx - 220 - 16, cy + bh/2 - 4), (cx - 220 + 16, cy + bh/2 - 4), (cx - 220, cy + bh/2 + 26)], fill=WHITE)
    ctext(d, (cx - 220, cy - 10), 'AI', F(66, 'Black'), GOLD)
    d.line([(cx - 60, cy), (cx + 90, cy)], fill=NAVY, width=8)
    d.polygon([(cx + 90, cy - 16), (cx + 90, cy + 16), (cx + 112, cy)], fill=NAVY)
    rrect(d, [cx + 120, cy - 70, cx + 260, cy + 70], 24, fill=BLUE, outline=NAVY, width=4)
    ctext(d, (cx + 190, cy), 'DM', F(40, 'Black'), WHITE)
    ctext(d, (cx, cy1 - 20), 'Comment karo "AI", link turant milega', F(30, 'SemiBold'), NAVY)

def diagram_workshop_cta(im, cont, date_str, price_str):
    """Calendar + price-tag panel for the workshop CTA beat."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    cx = (cx0 + cx1) / 2
    cy = (cy0 + cy1) / 2 - 40
    cw, ch = 480, 280
    rrect(d, [cx - cw/2, cy - ch/2, cx + cw/2, cy + ch/2], 26, fill=NAVY)
    rrect(d, [cx - 90, cy - ch/2 + 18, cx + 90, cy - ch/2 + 58], 14, fill=RED)
    ctext(d, (cx, cy - ch/2 + 38), 'LIVE CLASS', F(24, 'Black'), WHITE)
    ctext(d, (cx, cy - 20), date_str, F(32, 'Bold'), GOLD)
    ctext(d, (cx, cy + 50), price_str, F(34, 'Black'), WHITE)
    rrect(d, [cx - 160, cy + ch/2 + 30, cx + 160, cy + ch/2 + 96], 30, fill=GOLD)
    ctext(d, (cx, cy + ch/2 + 63), 'LINK IN BIO', F(34, 'Black'), NAVY)
    ctext(d, (cx, cy1 - 10), 'Abhi register karo!', F(30, 'SemiBold'), RED)
