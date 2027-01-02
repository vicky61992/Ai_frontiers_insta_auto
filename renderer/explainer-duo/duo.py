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

def diagram_price_compare(im, cont):
    """Two cards: 'OTHERS' recorded course (grey play icon, Rs 15-20k) vs 'HUMARI CLASS'
    live workshop (gold wrench/tool icon, Rs 199), same 'SAME SKILLS' label on top."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2
    cw, ch = 300, 280
    gap = 40
    lx = (cx0 + cx1) / 2 - gap / 2 - cw
    rx = (cx0 + cx1) / 2 + gap / 2

    GREY = (205, 205, 212)
    rrect(d, [lx, midY - ch / 2, lx + cw, midY + ch / 2], 22, fill=(238, 238, 242), outline=GREY, width=4)
    d.ellipse([lx + cw / 2 - 55, midY - ch / 2 + 40, lx + cw / 2 + 55, midY - ch / 2 + 150], fill=GREY)
    d.polygon([(lx + cw / 2 - 18, midY - ch / 2 + 70), (lx + cw / 2 - 18, midY - ch / 2 + 120),
               (lx + cw / 2 + 28, midY - ch / 2 + 95)], fill=WHITE)
    ctext(d, (lx + cw / 2, midY + ch / 2 - 70), 'RECORDED', F(24, 'Bold'), (120, 120, 130))
    ctext(d, (lx + cw / 2, midY + ch / 2 - 32), '₹15-20,000', F(28, 'ExtraBold'), (120, 120, 130))

    rrect(d, [rx, midY - ch / 2, rx + cw, midY + ch / 2], 22, fill=(255, 247, 224), outline=GOLD, width=5)
    d.ellipse([rx + cw / 2 - 55, midY - ch / 2 + 40, rx + cw / 2 + 55, midY - ch / 2 + 150], fill=GOLD)
    ctext(d, (rx + cw / 2, midY - ch / 2 + 95), 'LIVE', F(26, 'ExtraBold'), WHITE)
    ctext(d, (rx + cw / 2, midY + ch / 2 - 70), 'HANDS-ON', F(24, 'Bold'), NAVY)
    ctext(d, (rx + cw / 2, midY + ch / 2 - 32), '₹199', F(32, 'Black'), RED)

    ax0 = lx + cw + 6
    ax1 = rx - 6
    d.line([(ax0, midY), (ax1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(ax1 - 14, midY - 14), (ax1 - 14, midY + 14), (ax1, midY)], fill=NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'SAME SKILLS', F(26, 'Bold'), GREEN)

def diagram_computer_use(im, cont):
    """Laptop screen w/ AI cursor clicking app icons on one side, a tea-cup 'YOU'
    badge floating free on the other, and a lock/checkmark 'confirm' badge below
    for sensitive actions (payment/delete)."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    lw, lh = (cx1 - cx0) - 60, 330
    lx0, ly0 = cx0 + 30, (cy0 + cy1) / 2 - 190
    # laptop screen bezel
    rrect(d, [lx0, ly0, lx0 + lw, ly0 + lh], 20, fill=NAVY, outline=NAVY, width=4)
    rrect(d, [lx0 + 14, ly0 + 14, lx0 + lw - 14, ly0 + lh - 14], 12, fill=(234, 240, 248))
    # app icon grid (left half of screen)
    icon_cols, icon_rows = 3, 2
    gx0, gy0 = lx0 + 50, ly0 + 55
    gap = 110
    cur = None
    for r in range(icon_rows):
        for c in range(icon_cols):
            ix = gx0 + c * gap
            iy = gy0 + r * gap
            rrect(d, [ix, iy, ix + 80, iy + 80], 16, fill=(GOLD if (r, c) == (0, 1) else (210, 222, 238)), outline=NAVY, width=3)
            if (r, c) == (0, 1):
                cur = (ix + 40, iy + 40)
    # AI cursor/robot badge pointing at the highlighted (gold) icon
    if cur:
        rx, ry = cur[0] + 55, cur[1] + 45
        d.ellipse([rx - 34, ry - 34, rx + 34, ry + 34], fill=BLUE, outline=WHITE, width=5)
        ctext(d, (rx, ry), 'AI', F(26, 'Black'), WHITE)
        d.polygon([(cur[0] + 18, cur[1] + 18), (rx - 24, ry - 10), (rx - 10, ry - 24)], fill=BLUE)
    # 'YOU' badge, free, off to the side of the laptop (simple cup icon, no emoji)
    by = ly0 + lh / 2
    bx = cx1 - 70
    d.ellipse([bx - 55, by - 55, bx + 55, by + 55], fill=GOLD, outline=NAVY, width=5)
    rrect(d, [bx - 20, by - 22, bx + 20, by + 10], 6, fill=WHITE, outline=NAVY, width=3)
    d.arc([bx + 14, by - 18, bx + 34, by + 2], -90, 90, fill=NAVY, width=3)
    ctext(d, (bx, by + 30), 'TUM FREE', F(18, 'Bold'), NAVY)
    # confirm/lock badge below for sensitive actions (drawn padlock, no emoji)
    cby = ly0 + lh + 70
    rrect(d, [cx0 + 50, cby - 38, cx1 - 50, cby + 38], 20, fill=(255, 247, 224), outline=GOLD, width=4)
    lockx = cx0 + 100
    d.arc([lockx - 14, cby - 26, lockx + 14, cby - 2], 180, 360, fill=NAVY, width=5)
    rrect(d, [lockx - 18, cby - 12, lockx + 18, cby + 18], 6, fill=NAVY)
    ctext(d, ((cx0 + cx1) / 2 + 20, cby), 'Payment/Delete se pehle CONFIRM maangta hai', F(23, 'SemiBold'), NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Apni virtual screen mein kaam karta hai', F(30, 'SemiBold'), BLUE)

def diagram_doubt_clear(im, cont):
    """Stuck-video icon (pause + '?') vs. raised-hand icon -> checkmark, labeled
    'RECORDED = ATKA' / 'LIVE = TURANT SOLVE'. For the workshop-ad doubt-clearing angle."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2
    cw, ch = 300, 280
    gap = 40
    lx = (cx0 + cx1) / 2 - gap / 2 - cw
    rx = (cx0 + cx1) / 2 + gap / 2

    GREY = (205, 205, 212)
    rrect(d, [lx, midY - ch / 2, lx + cw, midY + ch / 2], 22, fill=(238, 238, 242), outline=GREY, width=4)
    d.ellipse([lx + cw / 2 - 55, midY - ch / 2 + 35, lx + cw / 2 + 55, midY - ch / 2 + 145], fill=GREY)
    d.rectangle([lx + cw / 2 - 22, midY - ch / 2 + 62, lx + cw / 2 - 6, midY - ch / 2 + 118], fill=WHITE)
    d.rectangle([lx + cw / 2 + 6, midY - ch / 2 + 62, lx + cw / 2 + 22, midY - ch / 2 + 118], fill=WHITE)
    ctext(d, (lx + cw / 2 + 60, midY - ch / 2 + 55), '?', F(48, 'Black'), RED)
    ctext(d, (lx + cw / 2, midY + ch / 2 - 70), 'RECORDED', F(24, 'Bold'), (120, 120, 130))
    ctext(d, (lx + cw / 2, midY + ch / 2 - 32), 'ATKA = ATKA', F(26, 'ExtraBold'), (120, 120, 130))

    rrect(d, [rx, midY - ch / 2, rx + cw, midY + ch / 2], 22, fill=(255, 247, 224), outline=GOLD, width=5)
    d.ellipse([rx + cw / 2 - 55, midY - ch / 2 + 35, rx + cw / 2 + 55, midY - ch / 2 + 145], fill=GOLD)
    d.polygon([(rx + cw / 2 - 10, midY - ch / 2 + 115), (rx + cw / 2 - 10, midY - ch / 2 + 55),
               (rx + cw / 2 + 10, midY - ch / 2 + 40), (rx + cw / 2 + 28, midY - ch / 2 + 60)], fill=WHITE)
    d.ellipse([rx + cw / 2 + 22, midY - ch / 2 + 95, rx + cw / 2 + 62, midY - ch / 2 + 135], fill=GREEN, outline=WHITE, width=4)
    d.line([(rx + cw / 2 + 32, midY - ch / 2 + 116), (rx + cw / 2 + 40, midY - ch / 2 + 124)], fill=WHITE, width=5)
    d.line([(rx + cw / 2 + 40, midY - ch / 2 + 124), (rx + cw / 2 + 54, midY - ch / 2 + 104)], fill=WHITE, width=5)
    ctext(d, (rx + cw / 2, midY + ch / 2 - 70), 'LIVE', F(26, 'ExtraBold'), NAVY)
    ctext(d, (rx + cw / 2, midY + ch / 2 - 32), 'TURANT SOLVE', F(24, 'ExtraBold'), RED)

    ax0 = lx + cw + 6
    ax1 = rx - 6
    d.line([(ax0, midY), (ax1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(ax1 - 14, midY - 14), (ax1 - 14, midY + 14), (ax1, midY)], fill=NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'HAATH UTHAO', F(26, 'Bold'), GREEN)

def diagram_live_handoff(im, cont):
    """Phone call icon -> hang up -> background gear/clock -> notification bell.
    Shows: start a Gemini Live call, hang up, it keeps working, pings you when done."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    n = 3
    seg = (cx1 - cx0) / n
    cx_call = cx0 + seg * 0.5
    cx_bg = cx0 + seg * 1.5
    cx_bell = cx0 + seg * 2.5

    # 1. phone call icon
    rrect(d, [cx_call - 55, midY - 80, cx_call + 55, midY + 80], 24, fill=GREEN, outline=NAVY, width=4)
    d.ellipse([cx_call - 22, midY - 22, cx_call + 22, midY + 22], fill=WHITE)
    ctext(d, (cx_call, midY), 'TALK', F(18, 'Bold'), GREEN)
    ctext(d, (cx_call, midY + 110), 'GEMINI LIVE', F(22, 'Bold'), NAVY)

    # arrow 1
    a1x0, a1x1 = cx_call + 60, cx_bg - 65
    d.line([(a1x0, midY), (a1x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 12), (a1x1 - 14, midY + 12), (a1x1, midY)], fill=NAVY)

    # 2. background gear/clock (hang up, still working)
    d.ellipse([cx_bg - 55, midY - 55, cx_bg + 55, midY + 55], outline=BLUE, width=10)
    d.ellipse([cx_bg - 6, midY - 6, cx_bg + 6, midY + 6], fill=BLUE)
    d.line([(cx_bg, midY), (cx_bg, midY - 38)], fill=BLUE, width=6)
    d.line([(cx_bg, midY), (cx_bg + 26, midY + 14)], fill=BLUE, width=6)
    ctext(d, (cx_bg, midY + 110), 'PHONE RAKHO', F(22, 'Bold'), NAVY)

    # arrow 2
    a2x0, a2x1 = cx_bg + 60, cx_bell - 65
    d.line([(a2x0, midY), (a2x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a2x1 - 14, midY - 12), (a2x1 - 14, midY + 12), (a2x1, midY)], fill=NAVY)

    # 3. notification bell (done)
    d.pieslice([cx_bell - 45, midY - 50, cx_bell + 45, midY + 50], 200, 340, fill=GOLD, outline=NAVY, width=4)
    rrect(d, [cx_bell - 10, midY + 38, cx_bell + 10, midY + 54], 8, fill=GOLD, outline=NAVY, width=3)
    d.ellipse([cx_bell + 24, midY - 56, cx_bell + 64, midY - 16], fill=RED, outline=WHITE, width=4)
    ctext(d, (cx_bell + 44, midY - 36), '1', F(22, 'Black'), WHITE)
    ctext(d, (cx_bell, midY + 110), 'DONE!', F(22, 'Bold'), NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Call ke baad bhi kaam chalta rehta hai', F(30, 'SemiBold'), BLUE)

def diagram_examples_badges(im, cont):
    """Two example-task badges (restaurant table booking, price compare) -> arrow -> 'TUM FREE' badge."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 20
    bw, bh = 220, 200
    gap = 50
    total = bw * 2 + gap
    lx0 = (cx0 + cx1) / 2 - total / 2 - 70

    def task_badge(x, label, kind):
        rrect(d, [x, midY - bh / 2, x + bw, midY + bh / 2], 20, fill=(234, 240, 248), outline=NAVY, width=4)
        iconY = midY - 30
        if kind == 'table':
            rrect(d, [x + bw / 2 - 45, iconY - 10, x + bw / 2 + 45, iconY + 10], 6, fill=(150, 110, 70))
            for lx in (x + bw / 2 - 35, x + bw / 2 + 35):
                d.line([(lx, iconY + 10), (lx, iconY + 55)], fill=(100, 75, 50), width=8)
        else:
            d.ellipse([x + bw / 2 - 45, iconY - 45, x + bw / 2 + 45, iconY + 45], fill=GOLD, outline=NAVY, width=4)
            ctext(d, (x + bw / 2, iconY), '₹', F(44, 'Black'), NAVY)
        ctext(d, (x + bw / 2, midY + bh / 2 - 34), label, F(22, 'Bold'), NAVY)

    task_badge(lx0, 'TABLE BOOK', 'table')
    task_badge(lx0 + bw + gap, 'PRICE COMPARE', 'price')

    bx = cx1 - 90
    d.ellipse([bx - 60, midY - 60, bx + 60, midY + 60], fill=GOLD, outline=NAVY, width=5)
    ctext(d, (bx, midY - 10), 'TUM', F(24, 'Black'), NAVY)
    ctext(d, (bx, midY + 22), 'FREE', F(24, 'Black'), NAVY)

    ax0, ax1 = lx0 + bw * 2 + gap + 10, bx - 65
    d.line([(ax0, midY), (ax1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(ax1 - 14, midY - 12), (ax1 - 14, midY + 12), (ax1, midY)], fill=NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Ye kaam karega, tum doosra kaam karo', F(30, 'SemiBold'), GREEN)

def diagram_workshop_cta(im, cont, date_str, price_str):
    """Final workshop-ad CTA card: big date pill, price burst, 'LINK IN BIO' banner."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2
    # date pill
    dy = midY - 90
    rrect(d, [cx0 + 40, dy - 55, cx1 - 40, dy + 55], 28, fill=NAVY)
    ctext(d, ((cx0 + cx1) / 2, dy), date_str, F(48, 'Black'), WHITE)
    ctext(d, ((cx0 + cx1) / 2, dy + 80), '6 - 9 PM IST', F(26, 'SemiBold'), NAVY)
    # price burst
    py = midY + 90
    pr = 85
    px = (cx0 + cx1) / 2
    d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=RED, outline=GOLD, width=6)
    ctext(d, (px, py - 16), price_str, F(40, 'Black'), WHITE)
    ctext(d, (px, py + 26), 'reg ₹599', F(20, 'Bold'), (255, 220, 220))
    ctext(d, ((cx0 + cx1) / 2, cy1 - 30), 'LINK IN BIO — abhi register karo', F(28, 'ExtraBold'), GREEN)

def diagram_whatsapp_muse(im, cont):
    """WhatsApp chat bubble (order request) -> MUSE AI badge -> green DONE checkmark badge."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    WA_GREEN = (37, 160, 88)
    pw, ph = 230, 300
    px0 = cx0 + 20
    py0 = midY - ph / 2
    rrect(d, [px0, py0, px0 + pw, py0 + ph], 28, fill=WHITE, outline=NAVY, width=5)
    rrect(d, [px0 + 10, py0 + 10, px0 + pw - 10, py0 + 56], 14, fill=WA_GREEN)
    ctext(d, (px0 + pw / 2, py0 + 33), 'WhatsApp', F(20, 'Bold'), WHITE)
    bx0, by0 = px0 + 18, py0 + 76
    bw, bh = pw - 36, 90
    rrect(d, [bx0, by0, bx0 + bw, by0 + bh], 16, fill=(220, 248, 220), outline=WA_GREEN, width=3)
    ctext(d, (bx0 + bw / 2, by0 + bh / 2 - 14), 'Mujhe biryani', F(20, 'Bold'), NAVY)
    ctext(d, (bx0 + bw / 2, by0 + bh / 2 + 18), 'order karo', F(20, 'Bold'), NAVY)
    ctext(d, (px0 + pw / 2, py0 + ph - 28), 'TUM TYPE KARO', F(18, 'Bold'), (120, 120, 130))

    musecx = (cx0 + cx1) / 2
    a1x0, a1x1 = px0 + pw + 15, musecx - 60
    d.line([(a1x0, midY - 30), (a1x1 - 14, midY - 30)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 42), (a1x1 - 14, midY - 18), (a1x1, midY - 30)], fill=NAVY)

    d.ellipse([musecx - 55, midY - 85, musecx + 55, midY + 25], fill=BLUE, outline=WHITE, width=5)
    ctext(d, (musecx, midY - 30), 'MUSE', F(22, 'Black'), WHITE)
    ctext(d, (musecx, midY + 55), 'KHUD KARTA HAI', F(18, 'Bold'), NAVY)

    donecx = cx1 - 95
    a2x0, a2x1 = musecx + 60, donecx - 60
    d.line([(a2x0, midY - 30), (a2x1 - 14, midY - 30)], fill=NAVY, width=6)
    d.polygon([(a2x1 - 14, midY - 42), (a2x1 - 14, midY - 18), (a2x1, midY - 30)], fill=NAVY)

    d.ellipse([donecx - 55, midY - 85, donecx + 55, midY + 25], fill=GREEN, outline=WHITE, width=5)
    d.line([(donecx - 22, midY - 28), (donecx - 6, midY - 10)], fill=WHITE, width=7)
    d.line([(donecx - 6, midY - 10), (donecx + 26, midY - 48)], fill=WHITE, width=7)
    ctext(d, (donecx, midY + 55), 'ORDER DONE', F(18, 'Bold'), NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Bas ek message, baaki Muse sambhalta hai', F(28, 'SemiBold'), GREEN)

def diagram_tools_countdown(im, cont):
    """Clock badge '3 GHANTE' -> arrow -> grid of 10 small tool-icon squares -> green checkmark 'SEEKHOGE' badge."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10

    # 1. clock badge
    ccx = cx0 + 95
    d.ellipse([ccx - 70, midY - 70, ccx + 70, midY + 70], fill=(255, 247, 224), outline=GOLD, width=6)
    d.line([(ccx, midY), (ccx, midY - 42)], fill=NAVY, width=7)
    d.line([(ccx, midY), (ccx + 28, midY + 16)], fill=NAVY, width=7)
    ctext(d, (ccx, midY + 100), '3 GHANTE', F(24, 'ExtraBold'), NAVY)

    # arrow 1
    a1x0, a1x1 = ccx + 80, cx0 + 240
    d.line([(a1x0, midY), (a1x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 12), (a1x1 - 14, midY + 12), (a1x1, midY)], fill=NAVY)

    # 2. grid of 10 tool-icon squares
    gx0 = cx0 + 260
    sq, gap = 44, 14
    cols = 5
    cols_colors = [GOLD, BLUE, GREEN, RED, (150, 110, 210)]
    for i in range(10):
        r, c = divmod(i, cols)
        x = gx0 + c * (sq + gap)
        y = midY - 70 + r * (sq + gap)
        rrect(d, [x, y, x + sq, y + sq], 10, fill=cols_colors[c], outline=NAVY, width=3)
    ctext(d, (gx0 + (cols * (sq + gap) - gap) / 2, midY + 100), '10+ AI TOOLS', F(22, 'ExtraBold'), NAVY)

    # arrow 2
    a2x0 = gx0 + cols * (sq + gap) + 10
    a2x1 = cx1 - 100
    d.line([(a2x0, midY), (a2x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a2x1 - 14, midY - 12), (a2x1 - 14, midY + 12), (a2x1, midY)], fill=NAVY)

    # 3. checkmark badge
    dcx = cx1 - 55
    d.ellipse([dcx - 55, midY - 55, dcx + 55, midY + 55], fill=GREEN, outline=WHITE, width=5)
    d.line([(dcx - 24, midY - 2), (dcx - 4, midY + 20)], fill=WHITE, width=8)
    d.line([(dcx - 4, midY + 20), (dcx + 28, midY - 24)], fill=WHITE, width=8)
    ctext(d, (dcx, midY + 100), 'SEEKHOGE', F(20, 'ExtraBold'), NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Koi prep nahi chahiye, sab live sikhaya jaayega', F(28, 'SemiBold'), BLUE)

def diagram_batch_timeline(im, cont):
    """Two pills on a timeline: '26-27 DEC' (gold, highlighted, '2026 ka AAKHRI') vs 'JANUARY' (grey, 'agla saal')."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    pw, ph = 300, 220
    gap = 60
    lx = (cx0 + cx1) / 2 - gap / 2 - pw
    rx = (cx0 + cx1) / 2 + gap / 2

    rrect(d, [lx, midY - ph / 2, lx + pw, midY + ph / 2], 24, fill=(255, 247, 224), outline=GOLD, width=6)
    ctext(d, (lx + pw / 2, midY - 50), '26-27', F(44, 'Black'), NAVY)
    ctext(d, (lx + pw / 2, midY + 6), 'DECEMBER', F(26, 'ExtraBold'), NAVY)
    ctext(d, (lx + pw / 2, midY + 60), '2026 KA AAKHRI', F(22, 'Bold'), RED)

    GREY = (205, 205, 212)
    rrect(d, [rx, midY - ph / 2, rx + pw, midY + ph / 2], 24, fill=(238, 238, 242), outline=GREY, width=5)
    ctext(d, (rx + pw / 2, midY - 50), 'JANUARY', F(38, 'Black'), (130, 130, 138))
    ctext(d, (rx + pw / 2, midY + 6), '2027', F(30, 'ExtraBold'), (130, 130, 138))
    ctext(d, (rx + pw / 2, midY + 60), 'AGLA SAAL', F(22, 'Bold'), (130, 130, 138))

    ax0, ax1 = lx + pw + 8, rx - 8
    d.line([(ax0, midY), (ax1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(ax1 - 14, midY - 14), (ax1 - 14, midY + 14), (ax1, midY)], fill=NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'Ab miss mat karo!', F(30, 'ExtraBold'), RED)

def diagram_airtel_reveal(im, cont):
    """SIM card icon -> arrow -> Adobe Express Premium badge with ₹4000 FREE label."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    simcx = cx0 + 150
    rrect(d, [simcx - 90, midY - 110, simcx + 90, midY + 110], 22, fill=RED, outline=NAVY, width=5)
    d.polygon([(simcx + 20, midY - 110), (simcx + 90, midY - 40), (simcx + 90, midY + 110), (simcx - 90, midY + 110), (simcx - 90, midY - 110)], fill=RED, outline=NAVY)
    rrect(d, [simcx - 45, midY - 45, simcx + 45, midY + 35], 10, fill=GOLD)
    ctext(d, (simcx, midY + 100), 'AIRTEL SIM', F(20, 'Bold'), NAVY)

    acx = (cx0 + cx1) / 2 + 10
    a1x0, a1x1 = simcx + 100, acx - 150
    d.line([(a1x0, midY), (a1x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 12), (a1x1 - 14, midY + 12), (a1x1, midY)], fill=NAVY)

    bcx = cx1 - 160
    rrect(d, [bcx - 120, midY - 115, bcx + 120, midY + 115], 24, fill=(255, 247, 224), outline=GOLD, width=6)
    ctext(d, (bcx, midY - 55), 'ADOBE', F(26, 'Black'), NAVY)
    ctext(d, (bcx, midY - 18), 'EXPRESS', F(26, 'Black'), NAVY)
    ctext(d, (bcx, midY + 30), '\u20b94,000', F(34, 'Black'), RED)
    ctext(d, (bcx, midY + 75), 'FREE 1 SAAL', F(20, 'ExtraBold'), GREEN)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Pehle se tumhare number mein chhupa hai', F(28, 'SemiBold'), BLUE)

def diagram_airtel_claim_flow(im, cont):
    """Airtel Thanks app icon -> arrow -> BENEFITS tab -> arrow -> green CLAIMED checkmark badge."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    n = 3
    seg = (cx1 - cx0) / n
    cx_app = cx0 + seg * 0.5
    cx_ben = cx0 + seg * 1.5
    cx_done = cx0 + seg * 2.5

    rrect(d, [cx_app - 60, midY - 70, cx_app + 60, midY + 70], 20, fill=RED, outline=NAVY, width=4)
    ctext(d, (cx_app, midY), 'AIRTEL', F(18, 'Black'), WHITE)
    ctext(d, (cx_app, midY + 100), 'THANKS APP', F(20, 'Bold'), NAVY)

    a1x0, a1x1 = cx_app + 65, cx_ben - 65
    d.line([(a1x0, midY), (a1x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 12), (a1x1 - 14, midY + 12), (a1x1, midY)], fill=NAVY)

    rrect(d, [cx_ben - 65, midY - 60, cx_ben + 65, midY + 60], 18, fill=(234, 240, 248), outline=NAVY, width=4)
    ctext(d, (cx_ben, midY), 'BENEFITS', F(18, 'Bold'), NAVY)
    ctext(d, (cx_ben, midY + 100), 'TAB', F(20, 'Bold'), NAVY)

    a2x0, a2x1 = cx_ben + 70, cx_done - 65
    d.line([(a2x0, midY), (a2x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a2x1 - 14, midY - 12), (a2x1 - 14, midY + 12), (a2x1, midY)], fill=NAVY)

    d.ellipse([cx_done - 55, midY - 55, cx_done + 55, midY + 55], fill=GREEN, outline=WHITE, width=5)
    d.line([(cx_done - 22, midY - 2), (cx_done - 4, midY + 18)], fill=WHITE, width=7)
    d.line([(cx_done - 4, midY + 18), (cx_done + 26, midY - 24)], fill=WHITE, width=7)
    ctext(d, (cx_done, midY + 100), '1 CLICK CLAIM', F(18, 'Bold'), NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Poore saal ke liye, ek hi baar mein', F(28, 'SemiBold'), GREEN)

def diagram_ai_design_outputs(im, cont):
    """Three badges: POSTER, RESUME, REELS THUMB -- what you can make with the free tool."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    bw, bh = 230, 240
    gap = 36
    total = bw * 3 + gap * 2
    lx0 = (cx0 + cx1) / 2 - total / 2
    cols = [RED, BLUE, GREEN]
    labels = ['POSTER', 'RESUME', 'REELS THUMB']
    for i in range(3):
        x = lx0 + i * (bw + gap)
        rrect(d, [x, midY - bh / 2, x + bw, midY + bh / 2], 22, fill=(234, 240, 248), outline=NAVY, width=4)
        d.ellipse([x + bw / 2 - 48, midY - bh / 2 + 28, x + bw / 2 + 48, midY - bh / 2 + 124], fill=cols[i])
        ctext(d, (x + bw / 2, midY - bh / 2 + 76), 'AI', F(26, 'Black'), WHITE)
        ctext(d, (x + bw / 2, midY + bh / 2 - 30), labels[i], F(19, 'ExtraBold'), NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Jo bhi banana ho, bas likh ke bolo', F(28, 'SemiBold'), BLUE)

def diagram_free_deadline(im, cont):
    """No-credit-card badge -> comment bubble 'AIRTEL' -> calendar badge '28 JAN' deadline."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    n = 3
    seg = (cx1 - cx0) / n
    cx_card = cx0 + seg * 0.5
    cx_comment = cx0 + seg * 1.5
    cx_cal = cx0 + seg * 2.5

    rrect(d, [cx_card - 70, midY - 48, cx_card + 70, midY + 48], 14, fill=(205, 205, 212), outline=NAVY, width=4)
    d.line([(cx_card - 55, midY - 40), (cx_card + 55, midY + 40)], fill=RED, width=8)
    d.line([(cx_card - 55, midY + 40), (cx_card + 55, midY - 40)], fill=RED, width=8)
    ctext(d, (cx_card, midY + 90), 'NO CARD', F(20, 'ExtraBold'), NAVY)

    speech_bubble(im, cx_comment, midY + 20, 'AIRTEL', F(24, 'Black'), w=190, h=85)
    ctext(d, (cx_comment, midY + 100), 'COMMENT', F(20, 'ExtraBold'), NAVY)

    d.pieslice([cx_cal - 55, midY - 55, cx_cal + 55, midY + 55], 0, 360, fill=(255, 247, 224), outline=GOLD, width=5)
    ctext(d, (cx_cal, midY - 10), '28', F(32, 'Black'), RED)
    ctext(d, (cx_cal, midY + 24), 'JAN', F(20, 'ExtraBold'), NAVY)
    ctext(d, (cx_cal, midY + 100), 'DEADLINE', F(20, 'ExtraBold'), NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Bilkul free, bas date yaad rakho', F(28, 'SemiBold'), GREEN)

def diagram_platform_badges(im, cont):
    """iOS + WhatsApp badges (active/available) vs a greyed-out Android badge ('jaldi aa raha hai')."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    bw, bh = 220, 220
    gap = 40
    total = bw * 3 + gap * 2
    lx0 = (cx0 + cx1) / 2 - total / 2

    def badge(x, lines, active):
        col = (255, 247, 224) if active else (238, 238, 242)
        outc = GOLD if active else (205, 205, 212)
        rrect(d, [x, midY - bh / 2, x + bw, midY + bh / 2], 20, fill=col, outline=outc, width=5)
        cc = GREEN if active else (180, 180, 188)
        d.ellipse([x + bw / 2 - 45, midY - bh / 2 + 25, x + bw / 2 + 45, midY - bh / 2 + 115], fill=cc)
        if active:
            d.line([(x + bw / 2 - 18, midY - bh / 2 + 71), (x + bw / 2 - 4, midY - bh / 2 + 87)], fill=WHITE, width=6)
            d.line([(x + bw / 2 - 4, midY - bh / 2 + 87), (x + bw / 2 + 22, midY - bh / 2 + 51)], fill=WHITE, width=6)
        else:
            ctext(d, (x + bw / 2, midY - bh / 2 + 72), '...', F(34, 'Black'), WHITE)
        ty = midY + bh / 2 - 34 - (14 if len(lines) > 1 else 0)
        for ln in lines:
            ctext(d, (x + bw / 2, ty), ln, F(21, 'Bold'), NAVY if active else (130, 130, 138))
            ty += 26

    badge(lx0, ['iOS'], True)
    badge(lx0 + bw + gap, ['WHATSAPP'], True)
    badge(lx0 + 2 * (bw + gap), ['ANDROID', 'JALDI'], False)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Abhi dono free, Android jald aa raha hai', F(28, 'SemiBold'), BLUE)

def diagram_voice_reveal(im, cont):
    """Mic icon -> arrow -> 'GPT-Live-1.2' badge with an '18 DEC' date tag and a green FREE ribbon."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    micx = cx0 + 140
    rrect(d, [micx - 55, midY - 95, micx + 55, midY + 40], 40, fill=(205, 205, 212), outline=NAVY, width=5)
    d.rectangle([micx - 6, midY + 40, micx + 6, midY + 85], fill=NAVY)
    d.line([(micx - 40, midY + 85), (micx + 40, midY + 85)], fill=NAVY, width=8)
    ctext(d, (micx, midY + 125), 'AWAAZ', F(22, 'Bold'), NAVY)

    bcx = (cx0 + cx1) / 2 + 60
    a1x0, a1x1 = micx + 75, bcx - 160
    d.line([(a1x0, midY - 20), (a1x1 - 14, midY - 20)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 32), (a1x1 - 14, midY - 8), (a1x1, midY - 20)], fill=NAVY)

    rrect(d, [bcx - 155, midY - 115, bcx + 155, midY + 95], 24, fill=(255, 247, 224), outline=GOLD, width=6)
    ctext(d, (bcx, midY - 60), 'GPT-LIVE-1.2', F(30, 'Black'), NAVY)
    ctext(d, (bcx, midY - 14), '18 DEC', F(24, 'ExtraBold'), RED)
    rrect(d, [bcx - 90, midY + 30, bcx + 90, midY + 78], 16, fill=GREEN)
    ctext(d, (bcx, midY + 54), 'FREE', F(26, 'Black'), WHITE)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Free account mein bhi free mil raha hai', F(28, 'SemiBold'), BLUE)

def diagram_voices_grid(im, cont):
    """Grid of 15 small voice-icon squares with one highlighted (gold) 'INDIA' voice badge -> FREE tag."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 20
    sq, gap = 46, 12
    cols = 5
    rows = 3
    gw = cols * (sq + gap) - gap
    gx0 = (cx0 + cx1) / 2 - gw / 2
    gy0 = midY - (rows * (sq + gap) - gap) / 2
    highlight = (1, 2)  # row, col for the Indian English voice
    for r in range(rows):
        for c in range(cols):
            x = gx0 + c * (sq + gap)
            y = gy0 + r * (sq + gap)
            is_hl = (r, c) == highlight
            rrect(d, [x, y, x + sq, y + sq], 10, fill=GOLD if is_hl else (210, 222, 238), outline=NAVY, width=3)
            if is_hl:
                ctext(d, (x + sq / 2, y + sq / 2), 'IN', F(18, 'Black'), NAVY)
    hlx = gx0 + highlight[1] * (sq + gap) + sq / 2
    hly = gy0 + highlight[0] * (sq + gap) + sq / 2
    rrect(d, [hlx - 70, hly + 46, hlx + 70, hly + 90], 14, fill=GREEN)
    ctext(d, (hlx, hly + 68), 'FREE', F(20, 'Black'), WHITE)
    ctext(d, ((cx0 + cx1) / 2, gy0 - 36), '15 NAYE VOICES', F(26, 'ExtraBold'), NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Ek Indian English voice bhi shaamil', F(28, 'SemiBold'), BLUE)

def diagram_audio_video_compare(im, cont):
    """Left card: mic icon, 'AWAAZ' / FREE (green). Right card: video-camera icon, 'VIDEO + SCREEN' / PAID (grey)."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2
    cw, ch = 300, 280
    gap = 40
    lx = (cx0 + cx1) / 2 - gap / 2 - cw
    rx = (cx0 + cx1) / 2 + gap / 2

    rrect(d, [lx, midY - ch / 2, lx + cw, midY + ch / 2], 22, fill=(255, 247, 224), outline=GOLD, width=5)
    d.ellipse([lx + cw / 2 - 55, midY - ch / 2 + 35, lx + cw / 2 + 55, midY - ch / 2 + 145], fill=GREEN)
    d.rectangle([lx + cw / 2 - 8, midY - ch / 2 + 125, lx + cw / 2 + 8, midY - ch / 2 + 150], fill=GREEN)
    d.line([(lx + cw / 2 - 30, midY - ch / 2 + 150), (lx + cw / 2 + 30, midY - ch / 2 + 150)], fill=GREEN, width=6)
    ctext(d, (lx + cw / 2, midY + ch / 2 - 70), 'AWAAZ', F(26, 'ExtraBold'), NAVY)
    ctext(d, (lx + cw / 2, midY + ch / 2 - 32), 'FREE', F(30, 'Black'), GREEN)

    GREY = (205, 205, 212)
    rrect(d, [rx, midY - ch / 2, rx + cw, midY + ch / 2], 22, fill=(238, 238, 242), outline=GREY, width=4)
    rrect(d, [rx + cw / 2 - 55, midY - ch / 2 + 50, rx + cw / 2 + 35, midY - ch / 2 + 125], 10, fill=GREY)
    d.polygon([(rx + cw / 2 + 35, midY - ch / 2 + 65), (rx + cw / 2 + 35, midY - ch / 2 + 110),
               (rx + cw / 2 + 70, midY - ch / 2 + 130), (rx + cw / 2 + 70, midY - ch / 2 + 45)], fill=GREY)
    ctext(d, (rx + cw / 2, midY + ch / 2 - 70), 'VIDEO/SCREEN', F(22, 'Bold'), (120, 120, 130))
    ctext(d, (rx + cw / 2, midY + ch / 2 - 32), 'PAID', F(30, 'Black'), (120, 120, 130))

    ax0 = lx + cw + 6
    ax1 = rx - 6
    d.line([(ax0, midY), (ax1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(ax1 - 14, midY - 14), (ax1 - 14, midY + 14), (ax1, midY)], fill=NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'NAYA MODEL', F(26, 'Bold'), GREEN)

def diagram_resolution_streak(im, cont):
    """Three year badges: 2025 and 2026 greyed/crossed ('resolution fail'), 2027 gold+highlighted ('iss baar pakka')."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    GREY = (205, 205, 212)
    bw, bh = 230, 220
    gap = 36
    total_w = bw * 3 + gap * 2
    startx = (cx0 + cx1) / 2 - total_w / 2
    years = [('2025', False), ('2026', False), ('2027', True)]
    for i, (yr, hl) in enumerate(years):
        bx = startx + i * (bw + gap)
        if hl:
            rrect(d, [bx, midY - bh / 2, bx + bw, midY + bh / 2], 22, fill=(255, 247, 224), outline=GOLD, width=6)
            ctext(d, (bx + bw / 2, midY - 30), yr, F(42, 'Black'), NAVY)
            ctext(d, (bx + bw / 2, midY + 50), 'ISS BAAR PAKKA', F(18, 'ExtraBold'), GREEN)
        else:
            rrect(d, [bx, midY - bh / 2, bx + bw, midY + bh / 2], 22, fill=(238, 238, 242), outline=GREY, width=5)
            ctext(d, (bx + bw / 2, midY - 30), yr, F(42, 'Black'), (150, 150, 158))
            ctext(d, (bx + bw / 2, midY + 50), 'RESOLUTION FAIL', F(17, 'Bold'), RED)
            d.line([(bx + 30, midY - 70), (bx + bw - 30, midY + 10)], fill=RED, width=8)
            d.line([(bx + 30, midY + 10), (bx + bw - 30, midY - 70)], fill=RED, width=8)
    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'Date nahi, deadline chahiye', F(28, 'ExtraBold'), NAVY)

def diagram_weekend_lock(im, cont):
    """Mini calendar grid with Sat-Sun highlighted gold + a drawn padlock + 'TEACHER LIVE' badge: a fixed slot, no excuse."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    # calendar card
    calw, calh = 280, 260
    calx = cx0 + 60
    rrect(d, [calx, midY - calh / 2, calx + calw, midY + calh / 2], 22, fill=WHITE, outline=NAVY, width=5)
    rrect(d, [calx, midY - calh / 2, calx + calw, midY - calh / 2 + 46], 22, fill=NAVY)
    ctext(d, (calx + calw / 2, midY - calh / 2 + 23), 'JANUARY', F(22, 'Black'), WHITE)
    days = ['M', 'T', 'W', 'T', 'F', 'S', 'S']
    cell = calw / 7
    gy0 = midY - calh / 2 + 70
    for i, dname in enumerate(days):
        gx = calx + i * cell
        hl = i >= 5
        if hl:
            rrect(d, [gx + 6, gy0, gx + cell - 6, gy0 + cell], 10, fill=GOLD)
        ctext(d, (gx + cell / 2, gy0 + cell / 2), dname, F(20, 'Bold'), NAVY if hl else (160, 160, 168))
    ctext(d, (calx + calw / 2, midY + calh / 2 - 26), '9-10 FIXED', F(20, 'ExtraBold'), RED)

    # arrow
    acx0 = calx + calw + 20
    acx1 = cx1 - 170
    ay = midY
    d.line([(acx0, ay), (acx1 - 14, ay)], fill=NAVY, width=6)
    d.polygon([(acx1 - 14, ay - 14), (acx1 - 14, ay + 14), (acx1, ay)], fill=NAVY)

    # lock + live badge
    lockcx = cx1 - 110
    rrect(d, [lockcx - 75, midY - 60, lockcx + 75, midY + 70], 20, fill=(255, 247, 224), outline=GOLD, width=5)
    d.arc([lockcx - 35, midY - 90, lockcx + 35, midY - 10], 180, 360, fill=NAVY, width=10)
    rrect(d, [lockcx - 45, midY - 30, lockcx + 45, midY + 40], 12, fill=NAVY)
    ctext(d, (lockcx, midY + 55), 'NO SKIP', F(18, 'Black'), RED)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Teacher saamne — chhutti ka scope nahi', F(26, 'SemiBold'), BLUE)

def diagram_notes_to_show(im, cont):
    """Notes/PDF icon -> arrow -> 'produced show' badge (music note + speaker + sfx spark icons)."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    notecx = cx0 + 150
    rrect(d, [notecx - 90, midY - 115, notecx + 90, midY + 115], 18, fill=WHITE, outline=NAVY, width=5)
    for i, ly in enumerate([-70, -38, -6, 26]):
        d.line([(notecx - 55, midY + ly), (notecx + 55 - (20 if i == 3 else 0), midY + ly)], fill=(170, 170, 178), width=8)
    ctext(d, (notecx, midY + 100), 'TUMHARE NOTES', F(18, 'Bold'), NAVY)

    bcx = cx1 - 160
    a1x0, a1x1 = notecx + 100, bcx - 130
    d.line([(a1x0, midY), (a1x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 12), (a1x1 - 14, midY + 12), (a1x1, midY)], fill=NAVY)

    rrect(d, [bcx - 125, midY - 115, bcx + 125, midY + 115], 24, fill=(255, 247, 224), outline=GOLD, width=6)
    # music note
    d.ellipse([bcx - 95, midY + 40, bcx - 65, midY + 64], fill=NAVY)
    d.line([(bcx - 67, midY + 52), (bcx - 67, midY - 40)], fill=NAVY, width=6)
    d.line([(bcx - 67, midY - 40), (bcx - 35, midY - 28)], fill=NAVY, width=6)
    # speaker icon
    rrect(d, [bcx - 10, midY + 10, bcx + 14, midY + 46], 4, fill=BLUE)
    d.polygon([(bcx + 14, midY + 10), (bcx + 40, midY - 6), (bcx + 40, midY + 62), (bcx + 14, midY + 46)], fill=BLUE)
    d.arc([bcx + 30, midY - 2, bcx + 58, midY + 58], -60, 60, fill=BLUE, width=5)
    # sfx spark
    sx, sy = bcx + 55, midY - 60
    d.line([(sx - 16, sy), (sx + 16, sy)], fill=RED, width=5)
    d.line([(sx, sy - 16), (sx, sy + 16)], fill=RED, width=5)
    d.line([(sx - 11, sy - 11), (sx + 11, sy + 11)], fill=RED, width=5)
    d.line([(sx - 11, sy + 11), (sx + 11, sy - 11)], fill=RED, width=5)
    ctext(d, (bcx, midY + 100), 'PRODUCED SHOW', F(20, 'ExtraBold'), NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Music + sound effects, sab apne aap', F(28, 'SemiBold'), GREEN)

def diagram_voices_showcase(im, cont):
    """Grid of 10 small voice/mic icon circles, labeled '10 VOICES / ACCENTS / LANGUAGES'."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 20
    cols = [GOLD, BLUE, GREEN, RED, (150, 110, 210)]
    sq, gap = 70, 18
    cols_n, rows_n = 5, 2
    gw = cols_n * (sq + gap) - gap
    gh = rows_n * (sq + gap) - gap
    gx0 = (cx0 + cx1) / 2 - gw / 2
    gy0 = midY - gh / 2
    for i in range(10):
        r, c = divmod(i, cols_n)
        x = gx0 + c * (sq + gap)
        y = gy0 + r * (sq + gap)
        col = cols[c]
        d.ellipse([x, y, x + sq, y + sq], fill=col, outline=NAVY, width=3)
        # tiny mic glyph
        mcx, mcy = x + sq / 2, y + sq / 2
        rrect(d, [mcx - 8, mcy - 16, mcx + 8, mcy + 4], 8, fill=WHITE)
        d.arc([mcx - 14, mcy - 6, mcx + 14, mcy + 14], 0, 180, fill=WHITE, width=4)
        d.line([(mcx, mcy + 14), (mcx, mcy + 22)], fill=WHITE, width=4)
    ctext(d, ((cx0 + cx1) / 2, gy0 - 36), '10 VOICES', F(30, 'Black'), NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Accents aur languages bhi badal sakte ho', F(28, 'SemiBold'), BLUE)

def diagram_night_revision(im, cont):
    """Moon/bed icon -> headphone icon -> mini radio-wave icon, labeled 'REVISION / LAMBI DRIVE'."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    n = 3
    seg = (cx1 - cx0) / n
    cx_moon = cx0 + seg * 0.5
    cx_phone = cx0 + seg * 1.5
    cx_wave = cx0 + seg * 2.5

    d.pieslice([cx_moon - 55, midY - 55, cx_moon + 55, midY + 55], -30, 210, fill=(90, 90, 160), outline=NAVY, width=4)
    d.ellipse([cx_moon - 25, midY - 65, cx_moon + 55, midY + 15], fill=BG_YELLOW)
    ctext(d, (cx_moon, midY + 100), 'RAAT KO', F(20, 'Bold'), NAVY)

    a1x0, a1x1 = cx_moon + 65, cx_phone - 65
    d.line([(a1x0, midY), (a1x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 12), (a1x1 - 14, midY + 12), (a1x1, midY)], fill=NAVY)

    d.arc([cx_phone - 48, midY - 55, cx_phone + 48, midY + 40], 180, 360, fill=NAVY, width=10)
    d.ellipse([cx_phone - 58, midY - 10, cx_phone - 28, midY + 35], fill=NAVY)
    d.ellipse([cx_phone + 28, midY - 10, cx_phone + 58, midY + 35], fill=NAVY)
    ctext(d, (cx_phone, midY + 100), 'REVISION', F(20, 'Bold'), NAVY)

    a2x0, a2x1 = cx_phone + 65, cx_wave - 65
    d.line([(a2x0, midY), (a2x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a2x1 - 14, midY - 12), (a2x1 - 14, midY + 12), (a2x1, midY)], fill=NAVY)

    bars = [20, 45, 65, 45, 20]
    bw = 14
    startx = cx_wave - (len(bars) * (bw + 6)) / 2
    for i, h in enumerate(bars):
        bx = startx + i * (bw + 6)
        d.rectangle([bx, midY - h / 2, bx + bw, midY + h / 2], fill=GOLD)
    ctext(d, (cx_wave, midY + 100), 'LAMBI DRIVE', F(20, 'Bold'), NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Bore nahi, radio show jaisa lagta hai', F(28, 'SemiBold'), RED)

def diagram_year_flip(im, cont):
    """'2026' grey card crossed by a turning page -> '2027' gold card, 'PEHLA BATCH' ribbon."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    GREY = (205, 205, 212)
    cw, ch = 300, 260
    gap = 60
    lx = (cx0 + cx1) / 2 - gap / 2 - cw
    rx = (cx0 + cx1) / 2 + gap / 2

    rrect(d, [lx, midY - ch / 2, lx + cw, midY + ch / 2], 22, fill=(238, 238, 242), outline=GREY, width=5)
    ctext(d, (lx + cw / 2, midY - 20), '2026', F(46, 'Black'), (150, 150, 158))
    ctext(d, (lx + cw / 2, midY + 60), 'KHATAM', F(22, 'Bold'), (150, 150, 158))

    rrect(d, [rx, midY - ch / 2, rx + cw, midY + ch / 2], 22, fill=(255, 247, 224), outline=GOLD, width=6)
    ctext(d, (rx + cw / 2, midY - 30), '2027', F(50, 'Black'), NAVY)
    rrect(d, [rx + 30, midY + 30, rx + cw - 30, midY + 78], 16, fill=GOLD)
    ctext(d, (rx + cw / 2, midY + 54), 'PEHLA BATCH', F(20, 'Black'), NAVY)

    ax0, ax1 = lx + cw + 8, rx - 8
    d.line([(ax0, midY), (ax1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(ax1 - 14, midY - 14), (ax1 - 14, midY + 14), (ax1, midY)], fill=NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'Confirm ho gaya!', F(28, 'ExtraBold'), GREEN)

def diagram_first_mover_race(im, cont):
    """One gold runner ahead ('JAN mein seekha') vs two grey runners behind ('MARCH tak sochte reh gaye')."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    GREY = (205, 205, 212)

    def runner(cx, cy, col, lead=False):
        d.ellipse([cx - 28, cy - 95, cx + 28, cy - 45], fill=col)
        rrect(d, [cx - 22, cy - 45, cx + 22, cy + 35], 16, fill=col)
        legoff = 22 if lead else 10
        d.line([(cx - 8, cy + 30), (cx - legoff, cy + 85)], fill=col, width=14)
        d.line([(cx + 8, cy + 30), (cx + legoff, cy + 85)], fill=col, width=14)
        d.line([(cx - 20, cy - 10), (cx - 55 if lead else cx - 40, cy - 35)], fill=col, width=12)
        d.line([(cx + 20, cy - 10), (cx + 55 if lead else cx + 40, cy + 10)], fill=col, width=12)

    trackY = midY + 110
    d.line([(cx0 + 20, trackY), (cx1 - 20, trackY)], fill=(180, 180, 188), width=5)

    runner(cx0 + 150, midY - 20, GOLD, lead=True)
    ctext(d, (cx0 + 150, midY + 120), 'JAN MEIN', F(20, 'ExtraBold'), NAVY)
    ctext(d, (cx0 + 150, midY + 148), 'SEEKHA', F(20, 'ExtraBold'), NAVY)

    runner(cx1 - 230, midY + 40, GREY)
    runner(cx1 - 140, midY + 55, GREY)
    ctext(d, (cx1 - 185, midY + 150), 'MARCH TAK', F(19, 'Bold'), (150, 150, 158))
    ctext(d, (cx1 - 185, midY + 176), 'SOCHTE REH GAYE', F(17, 'Bold'), (150, 150, 158))

    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'Pehle shuru = poora saal aage', F(27, 'ExtraBold'), RED)

def diagram_comment_ai(im, cont):
    """Speech bubble 'AI' -> arrow -> DM/link icon badge (keyword-comment CTA for this topic)."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    bcx = cx0 + 220
    speech_bubble(im, bcx, midY + 40, 'AI', F(34, 'Black'), w=200, h=100)
    ctext(d, (bcx, midY + 110), 'COMMENT KARO', F(20, 'ExtraBold'), NAVY)

    dcx = cx1 - 170
    a1x0, a1x1 = bcx + 130, dcx - 70
    d.line([(a1x0, midY), (a1x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 12), (a1x1 - 14, midY + 12), (a1x1, midY)], fill=NAVY)

    d.ellipse([dcx - 60, midY - 60, dcx + 60, midY + 60], fill=BLUE, outline=WHITE, width=5)
    d.line([(dcx - 26, midY - 6), (dcx + 10, midY - 6)], fill=WHITE, width=7)
    d.polygon([(dcx + 10, midY - 22), (dcx + 10, midY + 10), (dcx + 30, midY - 6)], fill=WHITE)
    ctext(d, (dcx, midY + 100), 'DM DETAILS', F(20, 'ExtraBold'), NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'Batch ki details seedha DM mein', F(28, 'ExtraBold'), GREEN)

def diagram_model_upgrade(im, cont):
    """Brain icon 'CLAUDE FREE' -> arrow -> 'SONNET 5.6' badge with a '21 DEC' date tag and a green FREE ribbon."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    micx = cx0 + 140
    d.ellipse([micx - 65, midY - 90, micx + 65, midY + 40], fill=(205, 205, 212), outline=NAVY, width=5)
    d.ellipse([micx - 35, midY - 60, micx + 5, midY - 10], fill=(205, 205, 212), outline=NAVY, width=3)
    d.ellipse([micx, midY - 60, micx + 35, midY - 10], fill=(205, 205, 212), outline=NAVY, width=3)
    ctext(d, (micx, midY + 78), 'CLAUDE FREE', F(22, 'Bold'), NAVY)

    bcx = (cx0 + cx1) / 2 + 60
    a1x0, a1x1 = micx + 80, bcx - 160
    d.line([(a1x0, midY - 20), (a1x1 - 14, midY - 20)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 32), (a1x1 - 14, midY - 8), (a1x1, midY - 20)], fill=NAVY)

    rrect(d, [bcx - 155, midY - 115, bcx + 155, midY + 95], 24, fill=(255, 247, 224), outline=GOLD, width=6)
    ctext(d, (bcx, midY - 60), 'SONNET 5.6', F(30, 'Black'), NAVY)
    ctext(d, (bcx, midY - 14), '21 DEC', F(24, 'ExtraBold'), RED)
    rrect(d, [bcx - 90, midY + 30, bcx + 90, midY + 78], 16, fill=GREEN)
    ctext(d, (bcx, midY + 54), 'FREE', F(26, 'Black'), WHITE)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Free plan ka naya default dimaag', F(28, 'SemiBold'), BLUE)

def diagram_claude_uses(im, cont):
    """Two cards: 'CODE CHECK' and 'DOC SAMJHO', both tagged FREE, joined by a plus sign."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2
    cw, ch = 300, 260
    gap = 60
    lx = (cx0 + cx1) / 2 - gap / 2 - cw
    rx = (cx0 + cx1) / 2 + gap / 2

    rrect(d, [lx, midY - ch / 2, lx + cw, midY + ch / 2], 22, fill=(230, 245, 230), outline=GREEN, width=5)
    d.rectangle([lx + cw / 2 - 55, midY - ch / 2 + 40, lx + cw / 2 + 55, midY - ch / 2 + 130], outline=NAVY, width=6)
    d.line([(lx + cw / 2 - 35, midY - ch / 2 + 65), (lx + cw / 2 - 10, midY - ch / 2 + 65)], fill=GREEN, width=6)
    d.line([(lx + cw / 2 - 35, midY - ch / 2 + 90), (lx + cw / 2 + 25, midY - ch / 2 + 90)], fill=GREEN, width=6)
    ctext(d, (lx + cw / 2, midY + ch / 2 - 70), 'CODE CHECK', F(24, 'ExtraBold'), NAVY)
    ctext(d, (lx + cw / 2, midY + ch / 2 - 32), 'FREE', F(28, 'Black'), GREEN)

    rrect(d, [rx, midY - ch / 2, rx + cw, midY + ch / 2], 22, fill=(230, 245, 230), outline=GREEN, width=5)
    rrect(d, [rx + cw / 2 - 50, midY - ch / 2 + 35, rx + cw / 2 + 50, midY - ch / 2 + 130], 10, fill=WHITE, outline=NAVY, width=5)
    for i in range(3):
        yy = midY - ch / 2 + 55 + i * 22
        d.line([(rx + cw / 2 - 30, yy), (rx + cw / 2 + 30, yy)], fill=(150, 150, 160), width=5)
    ctext(d, (rx + cw / 2, midY + ch / 2 - 70), 'DOC SAMJHO', F(24, 'ExtraBold'), NAVY)
    ctext(d, (rx + cw / 2, midY + ch / 2 - 32), 'FREE', F(28, 'Black'), GREEN)

    plusx = (cx0 + cx1) / 2
    d.line([(plusx - 22, midY), (plusx + 22, midY)], fill=NAVY, width=10)
    d.line([(plusx, midY - 22), (plusx, midY + 22)], fill=NAVY, width=10)
    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'JO PEHLE SIRF PAID MEIN THA', F(24, 'Bold'), RED)

def diagram_comment_claude(im, cont):
    """Speech bubble 'CLAUDE' -> arrow -> DM/link icon badge."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    bcx = cx0 + 220
    speech_bubble(im, bcx, midY + 40, 'CLAUDE', F(26, 'Black'), w=240, h=100)
    ctext(d, (bcx, midY + 110), 'COMMENT KARO', F(20, 'ExtraBold'), NAVY)

    dcx = cx1 - 170
    a1x0, a1x1 = bcx + 135, dcx - 70
    d.line([(a1x0, midY), (a1x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 12), (a1x1 - 14, midY + 12), (a1x1, midY)], fill=NAVY)

    d.ellipse([dcx - 60, midY - 60, dcx + 60, midY + 60], fill=BLUE, outline=WHITE, width=5)
    d.line([(dcx - 26, midY - 6), (dcx + 10, midY - 6)], fill=WHITE, width=7)
    d.polygon([(dcx + 10, midY - 22), (dcx + 10, midY + 10), (dcx + 30, midY - 6)], fill=WHITE)
    ctext(d, (dcx, midY + 100), 'DM LINK', F(20, 'ExtraBold'), NAVY)

def diagram_comment_keyword(im, cont):
    """Speech bubble 'AUDIO' -> arrow -> DM/link icon badge."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    bcx = cx0 + 220
    speech_bubble(im, bcx, midY + 40, 'AUDIO', F(30, 'Black'), w=230, h=100)
    ctext(d, (bcx, midY + 110), 'COMMENT KARO', F(20, 'ExtraBold'), NAVY)

    dcx = cx1 - 170
    a1x0, a1x1 = bcx + 130, dcx - 70
    d.line([(a1x0, midY), (a1x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 12), (a1x1 - 14, midY + 12), (a1x1, midY)], fill=NAVY)

    d.ellipse([dcx - 60, midY - 60, dcx + 60, midY + 60], fill=BLUE, outline=WHITE, width=5)
    d.line([(dcx - 26, midY - 6), (dcx + 10, midY - 6)], fill=WHITE, width=7)
    d.polygon([(dcx + 10, midY - 22), (dcx + 10, midY + 10), (dcx + 30, midY - 6)], fill=WHITE)
    ctext(d, (dcx, midY + 100), 'DM LINK', F(20, 'ExtraBold'), NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'Bilkul FREE hai', F(28, 'ExtraBold'), GREEN)

def diagram_app_juggle(im, cont):
    """Three scattered app icons (photo/video/mic), tilted and overlapping, with a red 'X jhanjhat' mark -> arrow -> a single question mark."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    GREY = (205, 205, 212)
    centers = [(-170, -40, -12), (0, 30, 8), (170, -20, -6)]
    labels = ['PHOTO', 'VIDEO', 'AUDIO']
    cxm = (cx0 + cx1) / 2
    for (dx, dy, rot), label in zip(centers, labels):
        bx, by = cxm + dx, midY + dy
        bw, bh = 150, 150
        rrect(d, [bx - bw / 2, by - bh / 2, bx + bw / 2, by + bh / 2], 22, fill=WHITE, outline=GREY, width=5)
        if label == 'PHOTO':
            d.polygon([(bx - 35, by + 30), (bx - 5, by - 15), (bx + 30, by + 30)], fill=(90, 140, 90))
            d.ellipse([bx + 10, by - 40, bx + 38, by - 12], fill=GOLD)
        elif label == 'VIDEO':
            rrect(d, [bx - 35, by - 25, bx + 15, by + 25], 8, fill=RED)
            d.polygon([(bx + 15, by - 18), (bx + 15, by + 18), (bx + 42, by)], fill=RED)
        else:
            d.rectangle([bx - 14, by - 35, bx + 14, by + 10], fill=NAVY)
            d.ellipse([bx - 14, by - 45, bx + 14, by - 17], fill=NAVY)
            d.line([(bx, by + 10), (bx, by + 35)], fill=NAVY, width=6)
        ctext(d, (bx, by + bh / 2 + 24), label, F(20, 'Bold'), (120, 120, 130))
    ctext(d, (cxm, cy1 - 30), 'Itna jhanjhat?!', F(32, 'ExtraBold'), RED)

def diagram_dreamlab_reveal(im, cont):
    """Canva 'C' badge -> arrow -> 'DREAM LAB' badge with FREE ribbon and 3 tiny media icons."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    CANVA_PURPLE = (124, 77, 255)
    ccx = cx0 + 170
    d.ellipse([ccx - 95, midY - 95, ccx + 95, midY + 95], fill=CANVA_PURPLE, outline=WHITE, width=6)
    ctext(d, (ccx, midY), 'Canva', F(34, 'Black'), WHITE)
    ctext(d, (ccx, midY + 125), 'CANVA', F(22, 'Bold'), NAVY)

    dcx = cx1 - 210
    ax0, ax1 = ccx + 105, dcx - 130
    d.line([(ax0, midY), (ax1 - 14, midY)], fill=NAVY, width=8)
    d.polygon([(ax1 - 14, midY - 16), (ax1 - 14, midY + 16), (ax1, midY)], fill=NAVY)

    rrect(d, [dcx - 130, midY - 95, dcx + 130, midY + 95], 26, fill=NAVY, outline=GOLD, width=5)
    ctext(d, (dcx, midY - 20), 'DREAM', F(30, 'Black'), WHITE)
    ctext(d, (dcx, midY + 22), 'LAB', F(30, 'Black'), GOLD)
    rrect(d, [dcx - 70, midY + 60, dcx + 70, midY + 100], 16, fill=GREEN)
    ctext(d, (dcx, midY + 80), 'FREE', F(20, 'Black'), WHITE)
    ctext(d, (dcx, midY + 125), 'image + video + audio', F(20, 'SemiBold'), NAVY)

def diagram_models_grid(im, cont):
    """Grid of model-name chips (Seedance, Kling, ElevenLabs + more) under a '15+ MODELS' label."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    names = ['SEEDANCE', 'KLING', 'ELEVENLABS', 'MINIMAX', '+ 11 MORE']
    cxm = (cx0 + cx1) / 2
    ctext(d, (cxm, cy0 + 40), '15+ AI MODELS', F(34, 'Black'), NAVY)
    chip_w, chip_h, gap = 260, 64, 16
    cols = 2
    startY = cy0 + 100
    for i, name in enumerate(names):
        row, col = divmod(i, cols)
        if i == len(names) - 1 and len(names) % cols == 1:
            x = cxm - chip_w / 2
        else:
            x = cxm - chip_w - gap / 2 + col * (chip_w + gap)
        y = startY + row * (chip_h + gap)
        hl = name in ('SEEDANCE', 'KLING', 'ELEVENLABS')
        rrect(d, [x, y, x + chip_w, y + chip_h], 16, fill=GOLD if hl else (230, 230, 238), outline=NAVY, width=3)
        ctext(d, (x + chip_w / 2, y + chip_h / 2), name, F(22, 'ExtraBold'), NAVY if hl else (120, 120, 130))
    ctext(d, (cxm, cy1 - 26), 'Video, image, audio — sab ek jagah', F(26, 'SemiBold'), BLUE)

def diagram_prompt_to_output(im, cont):
    """Prompt text box -> arrow -> three output badges (image/video/audio)."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    pw, ph = 280, 220
    px0 = cx0 + 20
    rrect(d, [px0, midY - ph / 2, px0 + pw, midY + ph / 2], 22, fill=WHITE, outline=NAVY, width=5)
    ctext(d, (px0 + pw / 2, midY - 50), '"ek cat ka', F(22, 'Bold'), NAVY)
    ctext(d, (px0 + pw / 2, midY - 14), 'video banao"', F(22, 'Bold'), NAVY)
    ctext(d, (px0 + pw / 2, midY + 60), 'PROMPT', F(20, 'ExtraBold'), (120, 120, 130))

    outx = cx1 - 150
    ax0, ax1 = px0 + pw + 20, outx - 100
    d.line([(ax0, midY), (ax1 - 14, midY)], fill=NAVY, width=7)
    d.polygon([(ax1 - 14, midY - 14), (ax1 - 14, midY + 14), (ax1, midY)], fill=NAVY)

    labels = ['IMAGE', 'VIDEO', 'AUDIO']
    colors = [GOLD, RED, BLUE]
    sp = 95
    starty = midY - sp
    for i, (lab, col) in enumerate(zip(labels, colors)):
        y = starty + i * sp
        d.ellipse([outx - 42, y - 42, outx + 42, y + 42], fill=col, outline=WHITE, width=4)
        ctext(d, (outx, y), lab[0], F(28, 'Black'), WHITE)
        ctext(d, (outx + 70, y), lab, F(20, 'ExtraBold'), NAVY)
    ctext(d, ((cx0 + cx1) / 2, cy1 - 20), 'Model choose karo, seedha ban jaaye', F(26, 'SemiBold'), GREEN)

def diagram_comment_dreamlab(im, cont):
    """Speech bubble 'DREAMLAB' -> arrow -> DM/link badge, plus a small 'FREE (limited quota)' note."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 10
    bcx = cx0 + 220
    speech_bubble(im, bcx, midY + 40, 'DREAMLAB', F(26, 'Black'), w=260, h=100)
    ctext(d, (bcx, midY + 110), 'COMMENT KARO', F(20, 'ExtraBold'), NAVY)

    dcx = cx1 - 170
    a1x0, a1x1 = bcx + 160, dcx - 70
    d.line([(a1x0, midY), (a1x1 - 14, midY)], fill=NAVY, width=6)
    d.polygon([(a1x1 - 14, midY - 12), (a1x1 - 14, midY + 12), (a1x1, midY)], fill=NAVY)

    d.ellipse([dcx - 60, midY - 60, dcx + 60, midY + 60], fill=BLUE, outline=WHITE, width=5)
    d.line([(dcx - 26, midY - 6), (dcx + 10, midY - 6)], fill=WHITE, width=7)
    d.polygon([(dcx + 10, midY - 22), (dcx + 10, midY + 10), (dcx + 30, midY - 6)], fill=WHITE)
    ctext(d, (dcx, midY + 100), 'DM LINK', F(20, 'ExtraBold'), NAVY)

    ctext(d, ((cx0 + cx1) / 2, cy0 + 26), 'FREE plan — quota limited', F(26, 'ExtraBold'), GREEN)
