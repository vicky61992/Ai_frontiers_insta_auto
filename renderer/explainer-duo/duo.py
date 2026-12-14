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

def diagram_flow(im, cont, items, highlight_idx=None):
    """cont = content rect (x0,y0,x1,y1) from whiteboard(). items = list of label strings (2-3).
    Draws evenly spaced boxes with arrows between them, one highlighted in NAVY."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2
    n = len(items)
    bw, bh = 260, 150
    total_w = cx1 - cx0
    gap = (total_w - n * bw) / (n - 1) if n > 1 else 0
    xs = []
    pad = 24
    for i, label in enumerate(items):
        bx = cx0 + i * (bw + gap)
        hl = (highlight_idx == i)
        rrect(d, [bx, midY - bh / 2, bx + bw, midY + bh / 2], 24,
              fill=NAVY if hl else (230, 230, 235), outline=NAVY, width=4)
        # break into 1-2 lines on spaces, else on '/' for compound words
        words = label.split(' ')
        if len(words) > 1:
            mid = len(words) // 2
            parts = [' '.join(words[:mid]), ' '.join(words[mid:])]
        elif '/' in label:
            segs = label.split('/')
            mid = len(segs) // 2 or 1
            parts = ['/'.join(segs[:mid]) + '/', '/'.join(segs[mid:])]
        else:
            parts = [label]
        # shrink font until every line fits the box width
        for sz in (34, 30, 26, 22, 19, 16):
            f = F(sz, 'Black')
            if all(d.textlength(p, font=f) <= bw - pad for p in parts):
                break
        col = WHITE if hl else NAVY
        if len(parts) == 1:
            ctext(d, (bx + bw / 2, midY), parts[0], f, col)
        else:
            ctext(d, (bx + bw / 2, midY - 18), parts[0], f, col)
            ctext(d, (bx + bw / 2, midY + 18), parts[1], f, col)
        xs.append((bx, bx + bw))
    for i in range(n - 1):
        x_start = xs[i][1] + 10
        x_end = xs[i + 1][0] - 10
        d.line([(x_start, midY), (x_end - 24, midY)], fill=NAVY, width=8)
        d.polygon([(x_end - 24, midY - 16), (x_end - 24, midY + 16), (x_end, midY)], fill=NAVY)

def detail_card(im, cont, title, lines, accent=GOLD):
    """cont = content rect. Draws a centered rounded card with a title and a few text lines
    (used for the workshop-CTA detail panel: dates, price, link)."""
    d = ImageDraw.Draw(im, 'RGBA')
    cx0, cy0, cx1, cy1 = cont
    cw, ch = cx1 - cx0, cy1 - cy0
    cardbox = [cx0 + cw * 0.06, cy0 + ch * 0.08, cx1 - cw * 0.06, cy1 - ch * 0.06]
    rrect(d, cardbox, 30, fill=WHITE, outline=accent, width=8)
    ft = F(44, 'Black')
    ctext(d, ((cardbox[0] + cardbox[2]) / 2, cardbox[1] + 70), title, ft, NAVY)
    d.line([(cardbox[0] + 40, cardbox[1] + 120), (cardbox[2] - 40, cardbox[1] + 120)], fill=(220, 220, 225), width=3)
    fl = F(38, 'Bold')
    y = cardbox[1] + 165
    lh = (cardbox[3] - 40 - y) / max(1, len(lines))
    for i, line in enumerate(lines):
        col = accent if i == len(lines) - 1 else NAVY
        ctext(d, ((cardbox[0] + cardbox[2]) / 2, y + i * lh + lh / 2), line, fl, col)
