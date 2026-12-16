"""Procedurally painted, photo-like pictures for the README illustrations.

Everything here is generated from code (landscapes, a city at night, coffee,
avatars), so the illustrations contain no real people or anyone else's photos.
"""
import io
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


# ------------------------------------------------------------------ helpers --
def _noise1d(n, octaves=5, seed=0):
    rng = np.random.default_rng(seed)
    out = np.zeros(n)
    amp, total = 1.0, 0.0
    for o in range(octaves):
        pts = 4 * 2 ** o + 1
        knots = rng.random(pts)
        xs = np.linspace(0, pts - 1, n)
        out += amp * np.interp(xs, np.arange(pts), knots)
        total += amp
        amp *= 0.5
    return out / total


def _noise2d(w, h, scale=8, octaves=4, seed=0):
    rng = np.random.default_rng(seed)
    out = np.zeros((h, w))
    amp, total = 1.0, 0.0
    for o in range(octaves):
        gw, gh = scale * 2 ** o, scale * 2 ** o
        grid = (rng.random((gh, gw)) * 255).astype(np.uint8)
        img = Image.fromarray(grid).resize((w, h), Image.BICUBIC)
        out += amp * (np.asarray(img, dtype=np.float32) / 255.0)
        total += amp
        amp *= 0.5
    return out / total


def _vgrad(w, h, stops):
    """Vertical gradient. stops = [(pos 0..1, (r,g,b)), ...]"""
    ys = np.linspace(0, 1, h)
    cols = np.zeros((h, 3))
    pos = [s[0] for s in stops]
    for ch in range(3):
        cols[:, ch] = np.interp(ys, pos, [s[1][ch] for s in stops])
    return np.repeat(cols[:, None, :], w, axis=1)


def _glow(arr, cx, cy, radius, color, strength):
    h, w, _ = arr.shape
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / radius
    k = np.clip(np.exp(-d * d) * strength, 0, 1)[..., None]
    return arr * (1 - k) + np.array(color) * k


def _grain(arr, amount=6, seed=1):
    rng = np.random.default_rng(seed)
    return arr + rng.normal(0, amount, arr.shape)


def _to_img(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def to_data_uri(img, quality=84):
    buf = io.BytesIO()
    img.convert("RGB").save(buf, "JPEG", quality=quality)
    import base64
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


# ------------------------------------------------------------------- scenes --
def mountains(w=800, h=800, seed=3, warm=True):
    if warm:
        sky = [(0, (38, 46, 102)), (0.38, (214, 110, 98)), (0.55, (250, 176, 110)), (0.62, (255, 214, 150))]
    else:
        sky = [(0, (70, 130, 200)), (0.5, (160, 200, 235)), (0.62, (225, 236, 245))]
    arr = _vgrad(w, h, sky)
    horizon = int(h * 0.62)
    if warm:
        arr = _glow(arr, w * 0.62, horizon - 30, w * 0.28, (255, 226, 170), 0.9)
        yy, xx = np.mgrid[0:h, 0:w]
        sun = ((xx - w * 0.62) ** 2 + (yy - (horizon - 34)) ** 2) < (w * 0.045) ** 2
        arr[sun] = (255, 240, 205)
    layers = [(0.18, 0.40), (0.12, 0.50), (0.10, 0.58)]
    tints = [(150, 100, 130), (95, 62, 98), (52, 36, 66)] if warm else [(120, 150, 185), (80, 110, 140), (45, 70, 90)]
    for i, ((amp, base), col) in enumerate(zip(layers, tints)):
        ridge = (base + amp * (_noise1d(w, 6, seed + i) - 0.5) * 2) * h
        ridge = np.minimum(ridge, horizon)
        yy = np.arange(h)[:, None]
        mask = yy >= ridge[None, :]
        mask[horizon:, :] = False
        arr[mask] = np.array(col)
    # lake with reflection
    top = arr[:horizon][::-1]
    refl = top[: h - horizon]
    ripple = (np.sin(np.arange(h - horizon)[:, None] * 0.9) * 3).astype(int)
    idx = (np.arange(w)[None, :] + ripple) % w
    refl = np.take_along_axis(refl, np.repeat(idx[..., None], 3, axis=2), axis=1)
    arr[horizon:] = refl * 0.72 + np.array((20, 24, 48)) * 0.28
    img = _to_img(_grain(arr, 4, seed)).filter(ImageFilter.GaussianBlur(0.6))
    return img


def city_night(w=800, h=800, seed=7):
    arr = _vgrad(w, h, [(0, (12, 14, 38)), (0.6, (48, 34, 86)), (0.82, (120, 64, 100))])
    rng = random.Random(seed)
    img = _to_img(arr)
    d = ImageDraw.Draw(img)
    for _ in range(120):
        x, y = rng.randrange(w), rng.randrange(int(h * 0.45))
        b = rng.randrange(150, 255)
        d.point((x, y), fill=(b, b, b))
    base = int(h * 0.9)
    x = -10
    while x < w:
        bw = rng.randrange(50, 120)
        bh = rng.randrange(int(h * 0.2), int(h * 0.62))
        shade = rng.randrange(14, 30)
        d.rectangle([x, base - bh, x + bw, h], fill=(shade, shade + 2, shade + 14))
        for wy in range(base - bh + 10, base - 6, 16):
            for wx in range(x + 8, x + bw - 8, 13):
                if rng.random() < 0.38:
                    warm = rng.random() < 0.8
                    d.rectangle([wx, wy, wx + 6, wy + 8], fill=(255, 214, 140) if warm else (170, 210, 255))
        x += bw + rng.randrange(2, 8)
    glow = Image.new("RGB", (w, h), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.rectangle([0, int(h * 0.7), w, h], fill=(255, 150, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(60))
    img = Image.blend(img, Image.fromarray(np.clip(np.asarray(img, dtype=np.int16) + np.asarray(glow) // 4, 0, 255).astype(np.uint8)), 0.8)
    d = ImageDraw.Draw(img)
    d.rectangle([0, base, w, h], fill=(10, 10, 18))
    for i in range(0, w, 34):  # street lights
        d.ellipse([i + 10, base - 4, i + 16, base + 2], fill=(255, 220, 150))
    return img.filter(ImageFilter.GaussianBlur(0.5))


def beach(w=800, h=800, seed=11):
    arr = _vgrad(w, h, [(0, (88, 160, 226)), (0.45, (170, 214, 240)), (0.47, (40, 140, 170)),
                        (0.62, (70, 180, 190)), (0.66, (230, 240, 235)), (0.7, (232, 210, 170)), (1, (214, 186, 140))])
    n = _noise2d(w, h, 6, 4, seed)
    arr[int(h * 0.7):] += (n[int(h * 0.7):, :, None] - 0.5) * 30
    img = _to_img(arr)
    d = ImageDraw.Draw(img)
    rng = random.Random(seed)
    for _ in range(14):  # clouds
        cx, cy = rng.randrange(w), rng.randrange(int(h * 0.3))
        for _ in range(6):
            r = rng.randrange(20, 50)
            ox, oy = rng.randrange(-60, 60), rng.randrange(-12, 12)
            d.ellipse([cx + ox - r, cy + oy - r * 0.6, cx + ox + r, cy + oy + r * 0.6], fill=(250, 252, 255))
    for i in range(8):  # waves
        y = int(h * 0.5) + i * 18
        d.line([(0, y), (w, y + rng.randrange(-4, 4))], fill=(120, 200, 210), width=2)
    # umbrella
    d.pieslice([w * 0.18, h * 0.66, w * 0.42, h * 0.84], 180, 360, fill=(230, 90, 70))
    d.line([(w * 0.30, h * 0.75), (w * 0.30, h * 0.88)], fill=(90, 70, 50), width=5)
    return img.filter(ImageFilter.GaussianBlur(1.2))


def forest(w=800, h=800, seed=5):
    arr = _vgrad(w, h, [(0, (196, 214, 214)), (1, (120, 150, 140))])
    img = _to_img(arr)
    rng = random.Random(seed)
    for layer in range(4):
        col = tuple(int(c) for c in np.array((150, 170, 165)) * (1 - layer * 0.22))
        d = ImageDraw.Draw(img)
        base = h * (0.55 + layer * 0.13)
        x = -40
        while x < w + 40:
            th = rng.randrange(int(h * 0.18), int(h * 0.34)) * (1 + layer * 0.2)
            tw = th * 0.38
            for k in range(5):
                f = k / 5
                d.polygon([(x, base - th + th * f * 0.9), (x - tw * (0.3 + f * 0.7) / 2, base - th * 0.25 + th * f * 0.2),
                           (x + tw * (0.3 + f * 0.7) / 2, base - th * 0.25 + th * f * 0.2)], fill=col)
            x += rng.randrange(24, 60)
        d.rectangle([0, base, w, h], fill=col)
        fog = Image.new("RGB", (w, h), (215, 225, 222))
        mask = Image.fromarray((np.clip(_vgrad(1, h, [(0, (0, 0, 0)), (1, (90, 90, 90))])[:, :, 0], 0, 255)).astype(np.uint8)).resize((w, h))
        img = Image.composite(fog, img, mask.point(lambda v: int(v * 0.35)))
    return img.filter(ImageFilter.GaussianBlur(0.8))


def coffee(w=800, h=800, seed=9):
    n = _noise2d(w, h, 3, 5, seed)
    stripes = (np.sin(np.linspace(0, 40, h)[:, None] + n * 12) + 1) / 2
    wood = np.stack([150 + stripes * 40, 100 + stripes * 30, 62 + stripes * 20], axis=2)
    img = _to_img(_grain(wood, 5, seed))
    shadow = Image.new("L", (w, h), 0)
    ImageDraw.Draw(shadow).ellipse([w * 0.2 + 20, h * 0.2 + 30, w * 0.8 + 20, h * 0.8 + 30], fill=120)
    shadow = shadow.filter(ImageFilter.GaussianBlur(30))
    img = Image.composite(Image.new("RGB", (w, h), (40, 25, 15)), img, shadow)
    d = ImageDraw.Draw(img)
    d.ellipse([w * 0.2, h * 0.2, w * 0.8, h * 0.8], fill=(240, 238, 232))       # saucer
    d.ellipse([w * 0.3, h * 0.3, w * 0.7, h * 0.7], fill=(250, 249, 246))       # cup rim
    d.ellipse([w * 0.33, h * 0.33, w * 0.67, h * 0.67], fill=(120, 70, 38))     # coffee
    d.ellipse([w * 0.36, h * 0.36, w * 0.64, h * 0.64], fill=(160, 100, 58))    # crema
    # latte heart
    cx, cy, s = w * 0.5, h * 0.5, w * 0.09
    d.ellipse([cx - s * 1.1, cy - s, cx + s * 0.1, cy + s * 0.2], fill=(244, 230, 210))
    d.ellipse([cx - s * 0.1, cy - s, cx + s * 1.1, cy + s * 0.2], fill=(244, 230, 210))
    d.polygon([(cx - s * 1.05, cy - s * 0.25), (cx + s * 1.05, cy - s * 0.25), (cx, cy + s * 1.1)], fill=(244, 230, 210))
    d.arc([w * 0.66, h * 0.44, w * 0.78, h * 0.56], -90, 90, fill=(250, 249, 246), width=16)  # handle
    return img.filter(ImageFilter.GaussianBlur(1.0))


def dunes(w=800, h=800, seed=13):
    arr = _vgrad(w, h, [(0, (240, 170, 120)), (0.45, (250, 214, 160))])
    img = _to_img(arr)
    d = ImageDraw.Draw(img)
    rng = random.Random(seed)
    for i in range(5):
        y0 = h * (0.4 + i * 0.13)
        amp = 40 + i * 10
        ph = rng.random() * 6
        pts = [(x, y0 + amp * math.sin(x / (140 + i * 30) + ph)) for x in range(0, w + 10, 10)]
        light = (236 - i * 12, 170 - i * 14, 110 - i * 12)
        d.polygon(pts + [(w, h), (0, h)], fill=light)
    return img.filter(ImageFilter.GaussianBlur(1.5))


def avatar(seed, size=160):
    rng = random.Random(seed)
    bgs = [(244, 162, 97), (42, 157, 143), (231, 111, 81), (138, 177, 125), (109, 104, 117), (233, 196, 106), (69, 123, 157)]
    skins = [(255, 220, 189), (241, 194, 150), (198, 134, 66), (141, 85, 36), (224, 172, 105)]
    hairs = [(40, 30, 25), (90, 56, 37), (20, 20, 20), (180, 130, 70), (60, 40, 30)]
    shirts = [(240, 240, 240), (50, 60, 90), (200, 70, 70), (60, 120, 90), (30, 30, 30)]
    S = size * 2
    img = Image.new("RGB", (S, S), rng.choice(bgs))
    d = ImageDraw.Draw(img)
    skin, hair, shirt = rng.choice(skins), rng.choice(hairs), rng.choice(shirts)
    d.ellipse([S * 0.16, S * 0.68, S * 0.84, S * 1.25], fill=shirt)          # shoulders
    d.rectangle([S * 0.44, S * 0.55, S * 0.56, S * 0.72], fill=skin)          # neck
    long_hair = rng.random() < 0.5
    if long_hair:
        d.rounded_rectangle([S * 0.27, S * 0.2, S * 0.73, S * 0.74], radius=S * 0.2, fill=hair)
    d.ellipse([S * 0.32, S * 0.22, S * 0.68, S * 0.62], fill=skin)            # face
    d.chord([S * 0.30, S * 0.16, S * 0.70, S * 0.50], 180, 360, fill=hair)    # hair top
    return img.resize((size, size), Image.LANCZOS)


SCENES = {
    "mountains": lambda: mountains(seed=3),
    "lake_day": lambda: mountains(seed=21, warm=False),
    "city": lambda: city_night(),
    "beach": lambda: beach(),
    "forest": lambda: forest(),
    "coffee": lambda: coffee(),
    "dunes": lambda: dunes(),
}
