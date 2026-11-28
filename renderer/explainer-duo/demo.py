import sys
from PIL import Image, ImageDraw
from duo import *

def bg(color):
    return Image.new('RGB', (W, H), color)

def frame1():
    """Student confused, whiteboard shows title, '?' bubble."""
    im = bg(BG_YELLOW).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    box = [40, 90, W - 40, 980]
    cont = whiteboard(im, box, ['MCP', 'PROBLEM', 'KAISE?', 'TERMS', 'TEST'], 0)
    ctext(d, ((cont[0] + cont[2]) / 2, cont[1] + 60), 'MCP kya hai?', F(70, 'Black'), NAVY)
    sx, sy = draw_student(im, W * 0.3, 1850, talk_phase=0.0, raise_hand=1.0)
    tx, ty = draw_teacher(im, W * 0.68, 1850, talk_phase=0.0, gesture=0.0)
    speech_bubble(im, sx, sy, '?', F(60, 'Black'))
    return im

def frame2():
    """Teacher explaining, whiteboard shows definition."""
    im = bg(BG_YELLOW).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    box = [40, 90, W - 40, 980]
    cont = whiteboard(im, box, ['MCP', 'PROBLEM', 'KAISE?', 'TERMS', 'TEST'], 2)
    ctext(d, ((cont[0] + cont[2]) / 2, cont[1] + 50), 'MCP =', F(56, 'Black'), NAVY)
    ctext(d, ((cont[0] + cont[2]) / 2, cont[1] + 130), 'Model Context Protocol', F(44, 'Bold'), BLUE)
    sx, sy = draw_student(im, W * 0.3, 1850, talk_phase=0.3, raise_hand=0.0)
    tx, ty = draw_teacher(im, W * 0.68, 1850, talk_phase=0.5, gesture=1.0)
    return im

def frame3():
    """Diagram: AI <-> MCP <-> Tools analogy (blue bg like reference's final panels)."""
    im = bg(BG_BLUE).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    box = [40, 90, W - 40, 980]
    cont = whiteboard(im, box, ['MCP', 'PROBLEM', 'KAISE?', 'TERMS', 'TEST'], 2)
    cx0, cy0, cx1, cy1 = cont
    midY = (cy0 + cy1) / 2 - 40
    boxes = [('AI', 140), ('MCP', 380), ('Tools', 620)]
    bw = 220
    xs = []
    for name, xoff in boxes:
        bx = cx0 + xoff
        rrect(d, [bx, midY - 60, bx + bw, midY + 60], 24, fill=NAVY if name == 'MCP' else (230, 230, 235), outline=NAVY, width=4)
        ctext(d, (bx + bw / 2, midY), name, F(44, 'Black'), WHITE if name == 'MCP' else NAVY)
        xs.append(bx + bw / 2)
    d.line([(xs[0] + 110, midY), (xs[1] - 110, midY)], fill=NAVY, width=8)
    d.polygon([(xs[1] - 110, midY - 14), (xs[1] - 110, midY + 14), (xs[1] - 90, midY)], fill=NAVY)
    d.line([(xs[1] + 110, midY), (xs[2] - 110, midY)], fill=NAVY, width=8)
    d.polygon([(xs[2] - 110, midY - 14), (xs[2] - 110, midY + 14), (xs[2] - 90, midY)], fill=NAVY)
    ctext(d, ((cx0 + cx1) / 2, midY + 130), 'MCP beech mein translator hai', F(36, 'SemiBold'), NAVY)
    sx, sy = draw_student(im, W * 0.3, 1850, talk_phase=0.1, raise_hand=0.0)
    tx, ty = draw_teacher(im, W * 0.68, 1850, talk_phase=0.2, gesture=0.6)
    return im

def frame4():
    """Student nods, whiteboard shows check."""
    im = bg(BG_BLUE).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    box = [40, 90, W - 40, 980]
    cont = whiteboard(im, box, ['MCP', 'PROBLEM', 'KAISE?', 'TERMS', 'TEST'], 4)
    ctext(d, ((cont[0] + cont[2]) / 2, (cont[1] + cont[3]) / 2), 'Ab samjhe! ✅', F(60, 'Black'), GREEN)
    sx, sy = draw_student(im, W * 0.3, 1850, talk_phase=0.4, raise_hand=1.0)
    tx, ty = draw_teacher(im, W * 0.68, 1850, talk_phase=0.1, gesture=0.0)
    speech_bubble(im, sx, sy, 'Ohh!', F(42, 'Black'), w=200)
    return im

if __name__ == '__main__':
    ims = [frame1(), frame2(), frame3(), frame4()]
    thumbs = [im.convert('RGB').resize((270, 480)) for im in ims]
    sheet = Image.new('RGB', (270 * 4, 480), (0, 0, 0))
    for i, th in enumerate(thumbs): sheet.paste(th, (i * 270, 0))
    sheet.save('demo_sheet.jpg', quality=90)
    print('saved')
