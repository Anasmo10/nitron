"""Nitron bundle ad — base picture (1080×1920, 30 fps) from the five takes, background kept as shot (client, 4 Dec).
python3 base.py body | A | B | C      → base/body/NNNNN.jpg (frames 78–627) or base/<hook>/NNNNN.jpg (frames 0–77)
Timeline (reel s): hook 0–2.60 · S1 wraps 2.60–6.75 · S2 Figure 8 6.75–11.68 (pause cut) · S3 offer 11.68–16.60
· S4 «هالعرض أكيد إلك» 16.60–17.91 · end card 17.91–20.91 (picture under it: 7812)."""
import cv2, numpy as np, os, sys, json
R = '/home/user/work/ad1/raw/'; OUT = '/home/user/work/ad1/base/'
FPS = 30; HOOK_F = 78; TOTAL_F = 628
ez = lambda x: x * x * (3 - 2 * x)
_cache = {}
P = '/home/user/work/ad1/cc/'          # the cut-out, relit and colour-cleaned (RGBA, raw space) — client 4 Dec: dark Nitron studio
def fr(n, s):
    """RGBA person (float32, premultiplied colour + alpha) of clip n at source second s"""
    d = P + n; ks = sorted(int(f[:5]) for f in os.listdir(d))
    k = int(np.clip(round(s * 29.97), ks[0], ks[-1]))
    if (n, k) not in _cache:
        if len(_cache) > 300: _cache.clear()
        im = cv2.imread(f'{d}/{k:05d}.png', cv2.IMREAD_UNCHANGED).astype(np.float32); a = im[..., 3:] / 255
        _cache[(n, k)] = np.dstack([im[..., :3] * a, a[..., 0]])
    return _cache[(n, k)]
_bd = {}
def backdrop(ow, oh, cx=540, cy=760, sc=1.0):
    """near-black studio with a purple glow behind his head (#76028A), darker toward the floor"""
    key = (ow, oh, cx, cy, sc)
    if key not in _bd:
        yy, xx = np.mgrid[0:oh, 0:ow].astype(np.float32)
        bg = np.zeros((oh, ow, 3), np.float32) + np.array([14, 10, 11], np.float32)
        r = np.sqrt((xx - cx) ** 2 + ((yy - cy) / 1.2) ** 2); g = np.exp(-(r / (720 * sc)) ** 2)[..., None]
        bg = bg + np.array([138, 2, 118], np.float32) * 0.55 * g
        t = np.clip((yy - oh * 0.68) / (oh * 0.32), 0, 1)[..., None]; bg = bg * (1 - 0.35 * t)
        _bd[key] = bg
    return _bd[key]
def view(im, cx, cy, z, ow=1080, oh=1920, bg=None):
    """the person seen by a camera at (cx,cy) with zoom z (source pixels), scaled to ow×oh and laid over the backdrop"""
    vw = 1080 / z; vh = vw * oh / ow
    if vh > 1920: vh = 1920; vw = vh * ow / oh
    x0 = float(np.clip(cx - vw / 2, 0, 1080 - vw)); y0 = float(np.clip(cy - vh / 2, 0, 1920 - vh))
    M = np.float32([[ow / vw, 0, -x0 * ow / vw], [0, oh / vh, -y0 * oh / vh]])
    pm = cv2.warpAffine(im, M, (ow, oh), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    a = np.clip(pm[..., 3:], 0, 1); col = pm[..., :3]
    if z > 1.2:   # a gentle unsharp mask on punch-ins (the source is 1080 wide)
        k_ = 0.35 * min(1, (z - 1.2) / 0.8); col = col * (1 + k_) - cv2.GaussianBlur(col, (0, 0), 1.2) * k_
    if bg is None: bg = backdrop(ow, oh)
    out = col + bg * (1 - a)
    return np.clip(out, 0, 255).astype(np.uint8)
def lerpk(keys, s):
    """keys = [(src_s, cx, cy, z), ...] → eased camera at src second s"""
    if s <= keys[0][0]: return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if a[0] <= s <= b[0]:
            u = ez((s - a[0]) / max(1e-6, b[0] - a[0])); return tuple(a[i] + (b[i] - a[i]) * u for i in (1, 2, 3))
    return keys[-1][1:]
# body sections: (reel start, reel end, clip, src at reel start, camera keys in SRC time; a key list switching
# at the same src second = a hard punch)
MED = (540, 900, 1.30)
SECTIONS = [
    (2.60, 6.75, 'IMG_7815', 0.80, [[(0.0, *MED), (3.28, 540, 900, 1.34)], [(3.30, 430, 800, 1.75), (4.95, 440, 810, 1.82)]]),
    (6.75, 7.57, 'IMG_7820', 1.10, [[(0.0, *MED), (1.92, 540, 900, 1.33)]]),
    (7.57, 11.68, 'IMG_7820', 2.34, [[(2.34, 450, 920, 1.62), (4.08, 455, 915, 1.70)], [(4.10, 540, 880, 1.22), (6.45, 540, 880, 1.28)]]),
    (11.68, 16.60, 'IMG_7826', 2.38, [[(0.0, 540, 860, 1.26), (7.30, 540, 840, 1.40)]]),
    (16.60, 17.91, 'IMG_7811', 2.74, [[(0.0, 560, 700, 1.62), (4.05, 560, 700, 1.70)]]),
    (17.91, 20.94, 'IMG_7812', 0.62, [[(0.0, *MED), (1.10, 540, 900, 1.31)]]),   # src clamps at 1.10 (the end card is opaque from 18.20)
]
def body_frame(f):
    t = f / FPS
    for t0, t1, clip, s0, keyset in SECTIONS:
        if t0 - 1e-6 <= t < t1:
            s = s0 + (t - t0)
            keys = [k for k in keyset if k[0][0] <= s or k is keyset[0]][-1]
            cx, cy, z = lerpk(keys, s); return view(fr(clip, s), cx, cy, z)
    return view(fr('IMG_7812', 1.10), *MED)
def s1_open(f):   # S1's picture before its voice starts (under the hook's last frames)
    s = 0.80 - (HOOK_F - f) / FPS; return view(fr('IMG_7815', s), *MED)
def hook_A(f):
    """split screen, top: the wrist wraps (7815 2.0–4.6) · bottom: the Figure 8 straps (7820 1.5–4.1); the last 8 frames
    the halves slide apart (top up, bottom down) and S1 is underneath"""
    t = f / FPS
    top = view(fr('IMG_7815', 2.0 + t), 470, 860, 1080 / 760, 1080, 960, backdrop(1080, 960, 540, 200, 0.9))
    bot = view(fr('IMG_7820', 1.5 + t), 450, 930, 1080 / 760, 1080, 960, backdrop(1080, 960, 540, 100, 0.9))
    o = ez(np.clip((f - 70) / 8, 0, 1))
    img = s1_open(f) if o > 0 else np.zeros((1920, 1080, 3), np.uint8)
    dy = int(o * 980)
    if 960 - dy > 0: img[0:960 - dy] = top[dy:960]
    if 960 + dy < 1920: img[960 + dy:1920] = bot[0:960 - dy]
    return img
def hook_B(f):
    """value math: the cloth backdrop (7826, blurred, brighter) behind two live product tiles; the overlay draws the
    tiles' frames, the «+», the gift tile and the result. Tiles: wraps (7815 2.0–4.6) at (60,360) 450×560, straps
    (7820 1.5–4.1) at (570,360) 450×560."""
    t = f / FPS
    bg = backdrop(1080, 1920, 540, 900, 1.15).astype(np.uint8).copy()
    for (x, y, clip, s0, cx, cy, ap) in [(60, 360, 'IMG_7815', 2.0, 640, 990, 0.0), (570, 360, 'IMG_7820', 1.5, 460, 1000, 0.40)]:
        k = ez(np.clip((t - ap) / 0.30, 0, 1))
        if k <= 0: continue
        tile = view(fr(clip, s0 + t), cx, cy, 1080 / 560, 450, 560, backdrop(450, 560, 225, 120, 0.6))
        h = int(560 * (0.86 + 0.14 * k)); w = int(450 * (0.86 + 0.14 * k)); tl = cv2.resize(tile, (w, h))
        xx, yy = x + (450 - w) // 2, y + (560 - h) // 2 + int((1 - k) * 40)
        m = np.zeros((h, w), np.float32); cv2.rectangle(m, (0, 0), (w - 1, h - 1), 1, -1)
        r = 34; mm = np.zeros((h, w), np.uint8); cv2.rectangle(mm, (r, 0), (w - r, h), 255, -1); cv2.rectangle(mm, (0, r), (w, h - r), 255, -1)
        for c in [(r, r), (w - r, r), (r, h - r), (w - r, h - r)]: cv2.circle(mm, c, r, 255, -1, cv2.LINE_AA)
        a = (mm.astype(np.float32) / 255 * k)[..., None]
        roi = bg[yy:yy + h, xx:xx + w].astype(np.float32); bg[yy:yy + h, xx:xx + w] = (tl * a + roi * (1 - a)).astype(np.uint8)
    if f >= 72:   # quick zoom-through into S1
        u = ez((f - 71) / 7); s1 = s1_open(f); M_ = cv2.getRotationMatrix2D((540, 900), 0, 1 + 0.6 * u); bgz = cv2.warpAffine(bg, M_, (1080, 1920)); return cv2.addWeighted(bgz, 1 - u, s1, u, 0)
    return bg
def hook_C(f):
    """macro → pull-out on the wrap (7815 2.2–4.8): starts tight on the wrap in his hand, follows it to the raised,
    wrapped fist, then pulls out to the medium shot"""
    t = f / FPS; s = 2.2 + t
    keys = [(2.2, 640, 1000, 2.7), (3.05, 600, 960, 2.4), (3.45, 380, 800, 2.1), (3.95, 420, 820, 1.75), (4.80, 540, 900, 1.32)]
    cx, cy, z = lerpk(keys, s); return view(fr('IMG_7815', s), cx, cy, z)
if __name__ == '__main__':
    what = sys.argv[1]; d = OUT + what; os.makedirs(d, exist_ok=True)
    rng = range(HOOK_F, TOTAL_F) if what == 'body' else range(0, HOOK_F)
    fn = {'body': body_frame, 'A': hook_A, 'B': hook_B, 'C': hook_C}[what]
    for f in rng: cv2.imwrite(f'{d}/{f:05d}.jpg', fn(f), [cv2.IMWRITE_JPEG_QUALITY, 94])
    print(what, len(rng), 'frames')
