"""Generates flat-design placeholder PNG product images for FutureBox (no external deps)."""
import struct
import zlib
import os
import random

SIZE = 640
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "images")


def write_png(filename, pixels, width, height):
    def chunk(tag, data):
        c = tag + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)

    sig = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        for x in range(width):
            r, g, b = pixels[y * width + x]
            raw += bytes((r, g, b))
    idat = zlib.compress(bytes(raw), 9)
    with open(filename, "wb") as f:
        f.write(sig)
        f.write(chunk(b"IHDR", ihdr))
        f.write(chunk(b"IDAT", idat))
        f.write(chunk(b"IEND", b""))


def lerp(a, b, t):
    return a + (b - a) * t


def mix(c1, c2, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(lerp(c1[i], c2[i], t)) for i in range(3))


def new_canvas(bg_top, bg_bottom):
    px = [(0, 0, 0)] * (SIZE * SIZE)
    for y in range(SIZE):
        t = y / (SIZE - 1)
        color = mix(bg_top, bg_bottom, t)
        for x in range(SIZE):
            px[y * SIZE + x] = color
    return px


def set_px(px, x, y, color):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        px[y * SIZE + x] = color


def blend_px(px, x, y, color, alpha):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        base = px[y * SIZE + x]
        px[y * SIZE + x] = mix(base, color, alpha)


def fill_circle(px, cx, cy, r, color, alpha=1.0):
    r2 = r * r
    for y in range(int(cy - r), int(cy + r) + 1):
        for x in range(int(cx - r), int(cx + r) + 1):
            dx, dy = x - cx, y - cy
            if dx * dx + dy * dy <= r2:
                blend_px(px, x, y, color, alpha)


def fill_ring(px, cx, cy, r_outer, r_inner, color, alpha=1.0):
    ro2, ri2 = r_outer * r_outer, r_inner * r_inner
    for y in range(int(cy - r_outer), int(cy + r_outer) + 1):
        for x in range(int(cx - r_outer), int(cx + r_outer) + 1):
            dx, dy = x - cx, y - cy
            d2 = dx * dx + dy * dy
            if ri2 <= d2 <= ro2:
                blend_px(px, x, y, color, alpha)


def fill_rounded_rect(px, x0, y0, x1, y1, radius, color, alpha=1.0):
    for y in range(int(y0), int(y1) + 1):
        for x in range(int(x0), int(x1) + 1):
            inside = True
            if x < x0 + radius and y < y0 + radius:
                inside = (x - (x0 + radius)) ** 2 + (y - (y0 + radius)) ** 2 <= radius ** 2
            elif x > x1 - radius and y < y0 + radius:
                inside = (x - (x1 - radius)) ** 2 + (y - (y0 + radius)) ** 2 <= radius ** 2
            elif x < x0 + radius and y > y1 - radius:
                inside = (x - (x0 + radius)) ** 2 + (y - (y1 - radius)) ** 2 <= radius ** 2
            elif x > x1 - radius and y > y1 - radius:
                inside = (x - (x1 - radius)) ** 2 + (y - (y1 - radius)) ** 2 <= radius ** 2
            if inside:
                blend_px(px, x, y, color, alpha)


def shadow(px, cx, cy, rx, ry, color=(0, 0, 0)):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            dx, dy = (x - cx) / rx, (y - cy) / ry
            d = dx * dx + dy * dy
            if d <= 1.0:
                alpha = 0.18 * (1 - d)
                blend_px(px, x, y, color, alpha)


def stars(px, seed, count=40):
    rnd = random.Random(seed)
    for _ in range(count):
        x, y = rnd.randint(0, SIZE - 1), rnd.randint(0, int(SIZE * 0.55))
        r = rnd.choice([1, 1, 2])
        blend_px(px, x, y, (255, 255, 255), rnd.uniform(0.35, 0.85))
        if r == 2:
            blend_px(px, x + 1, y, (255, 255, 255), 0.3)
            blend_px(px, x, y + 1, (255, 255, 255), 0.3)


def save(name, px):
    os.makedirs(OUT_DIR, exist_ok=True)
    write_png(os.path.join(OUT_DIR, name), px, SIZE, SIZE)
    print("wrote", name)


C = SIZE / 2
NEON_CYAN = (79, 209, 255)
NEON_PURPLE = (179, 136, 255)
NEON_GREEN = (0, 229, 160)
NEON_PINK = (255, 110, 199)
NEON_AMBER = (255, 176, 60)

# 1. NeuroLens - AR gozlugu
px = new_canvas((18, 22, 46), (44, 36, 92))
shadow(px, C, C + 150, 190, 36)
fill_rounded_rect(px, C - 30, C - 24, C + 30, C + 12, 10, (70, 60, 120))
fill_rounded_rect(px, C - 210, C - 60, C - 60, C + 40, 34, (30, 34, 70))
fill_rounded_rect(px, C + 60, C - 60, C + 210, C + 40, 34, (30, 34, 70))
fill_rounded_rect(px, C - 195, C - 45, C - 75, C + 25, 26, NEON_CYAN, alpha=0.55)
fill_rounded_rect(px, C + 75, C - 45, C + 195, C + 25, 26, NEON_CYAN, alpha=0.55)
fill_circle(px, C - 150, C - 20, 16, (230, 250, 255), alpha=0.6)
fill_circle(px, C + 120, C - 20, 16, (230, 250, 255), alpha=0.6)
fill_rounded_rect(px, C - 260, C - 15, C - 210, C + 5, 10, (30, 34, 70))
fill_rounded_rect(px, C + 210, C - 15, C + 260, C + 5, 10, (30, 34, 70))
save("neurolens.png", px)

# 2. MindBand - odaklanma/uyku takip bandi
px = new_canvas((16, 40, 46), (24, 70, 78))
shadow(px, C, C + 190, 180, 34)
fill_ring(px, C, C - 10, 210, 165, NEON_GREEN, alpha=0.85)
fill_ring(px, C, C - 10, 165, 150, (10, 25, 30), alpha=0.9)
fill_circle(px, C, C - 175, 22, NEON_GREEN)
fill_circle(px, C, C - 175, 9, (230, 255, 245))
save("mindband.png", px)

# 3. HomeBot X - ev yardimcisi robot
px = new_canvas((30, 34, 48), (54, 58, 82))
shadow(px, C, C + 210, 190, 32)
fill_rounded_rect(px, C - 150, C - 40, C + 150, C + 200, 55, (210, 214, 226))
fill_rounded_rect(px, C - 110, C - 210, C + 110, C - 30, 46, (235, 238, 246))
fill_rounded_rect(px, C - 14, C - 250, C + 14, C - 205, 8, (150, 155, 170))
fill_circle(px, C, C - 258, 16, NEON_PURPLE)
fill_circle(px, C - 45, C - 120, 20, NEON_CYAN)
fill_circle(px, C + 45, C - 120, 20, NEON_CYAN)
fill_rounded_rect(px, C - 60, C - 45, C - 30, C - 25, 8, (170, 174, 190))
fill_rounded_rect(px, C + 30, C - 45, C + 60, C - 25, 8, (170, 174, 190))
fill_rounded_rect(px, C - 190, C + 10, C - 150, C + 130, 20, (190, 194, 208))
fill_rounded_rect(px, C + 150, C + 10, C + 190, C + 130, 20, (190, 194, 208))
save("homebot.png", px)

# 4. EcoPod - akilli bitki kapsulu
px = new_canvas((18, 42, 34), (28, 66, 50))
shadow(px, C, C + 210, 150, 30)
fill_rounded_rect(px, C - 110, C - 60, C + 110, C + 210, 90, (60, 100, 80))
fill_rounded_rect(px, C - 90, C - 30, C + 90, C + 190, 75, (24, 52, 40))
fill_circle(px, C, C - 70, 60, NEON_GREEN, alpha=0.35)
fill_rounded_rect(px, C - 6, C - 160, C + 6, C - 60, 6, (60, 140, 90))
fill_circle(px, C - 40, C - 180, 34, NEON_GREEN, alpha=0.9)
fill_circle(px, C + 34, C - 165, 26, NEON_GREEN, alpha=0.75)
save("ecopod.png", px)

# 5. AuraBuds - ortama gore ses deneyimi degistiren kulaklik
px = new_canvas((30, 20, 48), (60, 30, 90))
shadow(px, C, C + 150, 170, 40)
fill_circle(px, C, C, 230, NEON_PINK, alpha=0.10)
fill_circle(px, C, C, 170, NEON_PURPLE, alpha=0.12)
fill_rounded_rect(px, C - 150, C - 60, C - 40, C + 90, 40, (245, 246, 250))
fill_rounded_rect(px, C + 40, C - 60, C + 150, C + 90, 40, (245, 246, 250))
fill_circle(px, C - 95, C - 40, 32, NEON_PINK, alpha=0.85)
fill_circle(px, C + 95, C - 40, 32, NEON_CYAN, alpha=0.85)
save("aurabuds.png", px)

# 6. DreamBed - uyku ortamini otomatik ayarlayan yatak
px = new_canvas((14, 16, 40), (34, 30, 72))
stars(px, seed=7)
shadow(px, C, C + 190, 210, 30)
fill_rounded_rect(px, C - 220, C - 40, C + 220, C + 60, 26, (70, 64, 120))
fill_rounded_rect(px, C - 220, C + 10, C + 220, C + 170, 26, (100, 92, 160))
fill_rounded_rect(px, C - 210, C - 120, C - 150, C + 20, 18, (150, 140, 210))
fill_circle(px, C - 130, C - 20, 46, (235, 232, 250))
fill_circle(px, C + 30, C - 10, 40, (235, 232, 250))
fill_circle(px, C - 60, C - 90, 6, NEON_CYAN, alpha=0.9)
save("dreambed.png", px)

# 7. VoltBike - kendini sarj eden sehir bisikleti
px = new_canvas((30, 40, 20), (58, 76, 24))
shadow(px, C, C + 190, 210, 30)
fill_ring(px, C - 130, C + 110, 95, 68, (235, 238, 220), alpha=0.95)
fill_ring(px, C + 130, C + 110, 95, 68, (235, 238, 220), alpha=0.95)
fill_circle(px, C - 130, C + 110, 12, NEON_GREEN)
fill_circle(px, C + 130, C + 110, 12, NEON_GREEN)
fill_rounded_rect(px, C - 130, C + 30, C + 10, C + 60, 14, (230, 232, 90))
fill_rounded_rect(px, C - 10, C - 40, C + 130, C + 60, 14, (230, 232, 90))
fill_rounded_rect(px, C - 40, C - 90, C - 10, C + 20, 12, (230, 232, 90))
fill_rounded_rect(px, C - 70, C - 100, C + 10, C - 80, 10, (60, 50, 20))
fill_rounded_rect(px, C - 10, C + 5, C + 40, C + 25, 10, (60, 50, 20))
save("voltbike.png", px)

# 8. ThermoWear - vucut sicakligina gore ayarlanan akilli kiyafet
px = new_canvas((48, 20, 18), (90, 40, 26))
shadow(px, C, C + 210, 190, 32)
fill_rounded_rect(px, C - 130, C - 150, C + 130, C + 190, 50, (235, 120, 70))
fill_rounded_rect(px, C - 210, C - 130, C - 120, C + 70, 34, (210, 96, 52))
fill_rounded_rect(px, C + 120, C - 130, C + 210, C + 70, 34, (210, 96, 52))
fill_circle(px, C, C - 150, 40, (255, 236, 214))
fill_rounded_rect(px, C - 18, C - 40, C + 18, C + 100, 10, NEON_AMBER, alpha=0.9)
fill_circle(px, C, C - 20, 10, (255, 245, 230))
save("thermowear.png", px)

print("done")
