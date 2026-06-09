import tkinter as tk
import math
import time

W, H = 700, 820
BG = "#fdf6e3"

root = tk.Tk()
root.title("Para Paulina 🌻")
root.resizable(False, False)

cv = tk.Canvas(root, width=W, height=H, bg=BG, highlightthickness=0)
cv.pack()

# ── helpers ──────────────────────────────────────────────────────────────────

def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def lerp_color(c1, c2, t):
    r1, g1, b1 = hex_to_rgb(c1)
    r2, g2, b2 = hex_to_rgb(c2)
    r = int(r1 + (r2 - r1) * t)
    g = int(g1 + (g2 - g1) * t)
    b = int(b1 + (b2 - b1) * t)
    return f"#{r:02x}{g:02x}{b:02x}"

def oval(x, y, r, fill, outline="", width=1):
    cv.create_oval(x-r, y-r, x+r, y+r, fill=fill, outline=outline, width=width)

def draw_background():
    # soft warm gradient via stacked rectangles
    steps = 80
    for i in range(steps):
        t = i / steps
        col = lerp_color("#fff8e1", "#fce4b0", t)
        y0 = int(H * t)
        y1 = int(H * (t + 1/steps)) + 2
        cv.create_rectangle(0, y0, W, y1, fill=col, outline="")

    # subtle radial glow in centre-top
    for r in range(260, 0, -8):
        t = 1 - r / 260
        col = lerp_color("#fff8e1", "#ffe082", t * 0.35)
        cv.create_oval(W//2 - r, 60 - r, W//2 + r, 60 + r,
                       fill=col, outline="")

def draw_stem(x_bot, y_bot, x_top, y_top, thickness=7, color="#558B2F"):
    # curved stem using a small arc
    mx = (x_bot + x_top) / 2 + (x_top - x_bot) * 0.15
    my = (y_bot + y_top) / 2
    # draw multiple lines for thickness
    for d in range(-thickness//2, thickness//2 + 1):
        cv.create_line(x_bot + d*0.3, y_bot,
                       mx + d*0.3, my,
                       x_top + d*0.3, y_top,
                       smooth=True, fill=color, width=2)

def draw_leaf(cx, cy, angle_deg, size=1.0, flip=1):
    angle = math.radians(angle_deg)
    length = 48 * size
    width  = 20 * size
    tip_x  = cx + math.cos(angle) * length * flip
    tip_y  = cy + math.sin(angle) * length * flip
    side_angle = angle + math.pi / 2
    ctrl_x = cx + math.cos(angle) * length * 0.5 * flip
    ctrl_y = cy + math.sin(angle) * length * 0.5 * flip

    pts = []
    for t in [i / 20 for i in range(21)]:
        # bezier from base to tip (upper edge)
        x = (1-t)**2 * cx + 2*(1-t)*t*(ctrl_x + math.cos(side_angle)*width) + t**2 * tip_x
        y = (1-t)**2 * cy + 2*(1-t)*t*(ctrl_y + math.sin(side_angle)*width) + t**2 * tip_y
        pts.append((x, y))
    for t in [i / 20 for i in range(21)]:
        x = (1-t)**2 * tip_x + 2*(1-t)*t*(ctrl_x - math.cos(side_angle)*width) + t**2 * cx
        y = (1-t)**2 * tip_y + 2*(1-t)*t*(ctrl_y - math.sin(side_angle)*width) + t**2 * cy
        pts.append((x, y))

    flat = [v for pt in pts for v in pt]
    cv.create_polygon(flat, fill="#66BB6A", outline="#388E3C", width=1, smooth=True)

def draw_sunflower(cx, cy, size=1.0, angle_offset=0):
    petal_len  = int(52 * size)
    petal_w    = int(14 * size)
    core_r     = int(22 * size)
    inner_r    = int(16 * size)
    num_petals = 16

    # outer petals (shadow layer, slightly rotated)
    for i in range(num_petals):
        a = math.radians(i * 360 / num_petals + angle_offset + 11)
        px = cx + math.cos(a) * (petal_len * 0.72)
        py = cy + math.sin(a) * (petal_len * 0.72)
        ax = math.cos(a + math.pi/2)
        ay = math.sin(a + math.pi/2)
        pts = [
            cx + ax * petal_w * 0.4, cy + ay * petal_w * 0.4,
            px + ax * petal_w * 0.5, py + ay * petal_w * 0.5,
            cx + math.cos(a) * petal_len * 1.05, cy + math.sin(a) * petal_len * 1.05,
            px - ax * petal_w * 0.5, py - ay * petal_w * 0.5,
            cx - ax * petal_w * 0.4, cy - ay * petal_w * 0.4,
        ]
        cv.create_polygon(pts, fill="#F9A825", outline="", smooth=True)

    # main petals
    for i in range(num_petals):
        a = math.radians(i * 360 / num_petals + angle_offset)
        px = cx + math.cos(a) * (petal_len * 0.75)
        py = cy + math.sin(a) * (petal_len * 0.75)
        ax = math.cos(a + math.pi/2)
        ay = math.sin(a + math.pi/2)
        pts = [
            cx + ax * petal_w * 0.45, cy + ay * petal_w * 0.45,
            px + ax * petal_w * 0.55, py + ay * petal_w * 0.55,
            cx + math.cos(a) * petal_len, cy + math.sin(a) * petal_len,
            px - ax * petal_w * 0.55, py - ay * petal_w * 0.55,
            cx - ax * petal_w * 0.45, cy - ay * petal_w * 0.45,
        ]
        shade = "#FDD835" if i % 2 == 0 else "#FFEE58"
        cv.create_polygon(pts, fill=shade, outline="#F9A825", width=1, smooth=True)

    # petal vein lines
    for i in range(num_petals):
        a = math.radians(i * 360 / num_petals + angle_offset)
        cv.create_line(cx, cy,
                       cx + math.cos(a) * petal_len * 0.85,
                       cy + math.sin(a) * petal_len * 0.85,
                       fill="#F57F17", width=1)

    # dark outer ring of center
    cv.create_oval(cx-core_r, cy-core_r, cx+core_r, cy+core_r,
                   fill="#4E342E", outline="#3E2723", width=2)
    # inner ring
    cv.create_oval(cx-inner_r, cy-inner_r, cx+inner_r, cy+inner_r,
                   fill="#5D4037", outline="")

    # seed pattern — spiral dots
    num_seeds = 32
    for i in range(num_seeds):
        r_seed = inner_r * 0.85 * math.sqrt(i / num_seeds)
        a_seed = math.radians(i * 137.5)   # golden angle
        sx = cx + r_seed * math.cos(a_seed)
        sy = cy + r_seed * math.sin(a_seed)
        seed_r = max(1.5, inner_r * 0.11 * (1 - i / num_seeds * 0.4))
        cv.create_oval(sx-seed_r, sy-seed_r, sx+seed_r, sy+seed_r,
                       fill="#3E2723", outline="")

    # shine spot
    shine_r = core_r * 0.28
    cv.create_oval(cx - core_r*0.35 - shine_r,
                   cy - core_r*0.35 - shine_r,
                   cx - core_r*0.35 + shine_r,
                   cy - core_r*0.35 + shine_r,
                   fill="#795548", outline="")

def draw_ribbon(cx, bot_y):
    # wrap band
    cv.create_rectangle(cx - 38, bot_y - 90, cx + 38, bot_y - 30,
                         fill="#E91E63", outline="#C2185B", width=2)
    # horizontal stripe
    cv.create_rectangle(cx - 38, bot_y - 68, cx + 38, bot_y - 52,
                         fill="#F06292", outline="")

    # left bow loop
    for off, alpha in [(0, 1.0), (3, 0.6)]:
        pts_l = [
            cx - 5, bot_y - 62,
            cx - 55 + off, bot_y - 105,
            cx - 65 + off, bot_y - 58,
            cx - 10, bot_y - 56,
        ]
        col = "#E91E63" if alpha == 1.0 else "#C2185B"
        cv.create_polygon(pts_l, fill=col, outline="#C2185B", width=1, smooth=True)

    # right bow loop
    for off, alpha in [(0, 1.0), (-3, 0.6)]:
        pts_r = [
            cx + 5, bot_y - 62,
            cx + 55 - off, bot_y - 105,
            cx + 65 - off, bot_y - 58,
            cx + 10, bot_y - 56,
        ]
        col = "#F48FB1" if alpha == 1.0 else "#E91E63"
        cv.create_polygon(pts_r, fill=col, outline="#C2185B", width=1, smooth=True)

    # centre knot
    cv.create_oval(cx - 12, bot_y - 72, cx + 12, bot_y - 50,
                   fill="#AD1457", outline="#880E4F", width=1)

    # ribbon tails
    cv.create_line(cx - 6, bot_y - 50, cx - 30, bot_y + 10,
                   cx - 18, bot_y + 35, smooth=True,
                   fill="#E91E63", width=5)
    cv.create_line(cx + 6, bot_y - 50, cx + 30, bot_y + 10,
                   cx + 20, bot_y + 38, smooth=True,
                   fill="#F06292", width=5)

def draw_message():
    # decorative box
    cv.create_rectangle(60, H - 195, W - 60, H - 20,
                         fill="#fff8e1", outline="#FFB300", width=2)
    cv.create_rectangle(65, H - 190, W - 65, H - 25,
                         fill="", outline="#FFE082", width=1)

    cv.create_text(W//2, H - 168,
                   text="Paulina",
                   font=("Georgia", 26, "italic bold"),
                   fill="#E65100")

    msg = "Tú iluminas cada lugar\ncomo un girasol bajo el sol.\nTus ojos son lo más bonito\nque he visto."
    cv.create_text(W//2, H - 100,
                   text=msg,
                   font=("Georgia", 13, "italic"),
                   fill="#5D4037",
                   justify="center")

    cv.create_text(W//2, H - 35,
                   text="— Con todo el cariño del mundo 🌻",
                   font=("Georgia", 11),
                   fill="#A1887F")

# ── layout: bouquet ───────────────────────────────────────────────────────────
# stems all converge near the ribbon at the bottom

WRAP_X  = W // 2
WRAP_Y  = 570   # where ribbon sits (top of wrap zone)
BOT_Y   = WRAP_Y + 90   # bottom of ribbon

# (stem_top_x, stem_top_y, size, angle_offset, leaf_side)
flowers = [
    (WRAP_X - 145, 155, 0.88, 10,   1),   # far left
    (WRAP_X - 78,  105, 0.95, -8,   1),   # mid-left
    (WRAP_X,        72, 1.10,  0,   0),   # centre (tallest)
    (WRAP_X + 78,  108, 0.95, 12,  -1),   # mid-right
    (WRAP_X + 145, 158, 0.88, -5,  -1),   # far right
    # two small ones peeking from behind
    (WRAP_X - 48,  190, 0.70, 20,   1),
    (WRAP_X + 48,  193, 0.70, -15, -1),
]

# ── draw everything ───────────────────────────────────────────────────────────

draw_background()

# stems (draw before flowers so flowers sit on top)
for (tx, ty, sz, ao, lflip) in flowers:
    bx = WRAP_X + (tx - WRAP_X) * 0.15   # stems converge
    draw_stem(bx, WRAP_Y, tx, ty + int(55 * sz), thickness=int(8 * sz))

# leaves
leaf_data = [
    (flowers[0][0] + 18, flowers[0][1] + 110,  -50,  1.0,  1),
    (flowers[1][0] + 12, flowers[1][1] + 120,  -60,  0.9,  1),
    (flowers[3][0] - 12, flowers[3][1] + 115,  -120, 0.9, -1),
    (flowers[4][0] - 18, flowers[4][1] + 108,  -130, 1.0, -1),
    (flowers[0][0] + 30, flowers[0][1] + 200,  -40,  0.75, 1),
    (flowers[4][0] - 30, flowers[4][1] + 198,  -140, 0.75,-1),
]
for (lx, ly, la, ls, lf) in leaf_data:
    draw_leaf(lx, ly, la, ls, lf)

# ribbon
draw_ribbon(WRAP_X, BOT_Y)

# sunflowers (back small ones first)
for (tx, ty, sz, ao, lflip) in flowers[5:]:
    draw_sunflower(tx, ty, sz, ao)

for (tx, ty, sz, ao, lflip) in flowers[:5]:
    draw_sunflower(tx, ty, sz, ao)

# message card
draw_message()

root.mainloop()
