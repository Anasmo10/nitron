"""Nitron bundle ad — cut-out pass 2 (the EP05/EP07 method, in raw space): python3 matte_ad.py <clip> <k0> <k1>
  1. alpha   BiRefNet-portrait (ml_ad.py) on every second raw frame; the frame between = its two neighbours moved onto it
             by optical flow; then a flow-compensated 3-frame median (steady edges, a fast hand keeps its fingers)
  2. only him  pieces not joined to him are dropped (the curtain rod at the top of the frame)
  3. close   thin cracks inside him (motion blur between fingers) below the hair; the hair keeps the model's soft edge
  4. unsure  where the model is unsure (0.06–0.94) below the head, the pixel's own colour decides: the cloth's colour →
             backdrop, unlike it → him (motion blur over the cloth)
  5. loops   cloth seen through the Figure 8 loops: inside him, pixels that are the cloth's colour and bright and grey are
             carved out, only in large pieces and away from the face and the microphone
  6. colour  in the soft edge the cloth is taken out of the pixel (F = (I − (1−a)·B)/a, B = the cloth pushed inward), so no
             white fringe is left on the dark studio
Writes persons/<clip>/NNNN.png (RGBA, raw 1080×1920)."""
import sys, os, numpy as np, cv2
B = '/home/user/work/ad1'; n = sys.argv[1]; k0, k1 = int(sys.argv[2]), int(sys.argv[3])
OUT = f'{B}/persons/{n}'; os.makedirs(OUT, exist_ok=True)
NRAW = len(os.listdir(f'{B}/raw/{n}'))
raw = lambda k: cv2.imread(f'{B}/raw/{n}/{k:04d}.jpg')
small = lambda im: cv2.cvtColor(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
gx, gy = np.meshgrid(np.arange(1080, dtype=np.float32), np.arange(1920, dtype=np.float32))
def ml(k):
    p = f'{B}/ml/{n}/{k:04d}.png'
    return cv2.imread(p, 0).astype(np.float32) / 255 if os.path.exists(p) else None
FL = {}
def warp(a, fr, to):
    if (fr, to) not in FL:
        f = dis.calc(small(raw(to)), small(raw(fr)), None); FL[(fr, to)] = cv2.resize(f, (1080, 1920)) * 2
    f = FL[(fr, to)]; return cv2.remap(a, gx + f[..., 0], gy + f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
ks = [k for k in range(k0 - 1, k1 + 2) if 0 <= k < NRAW]; AL = {}
for k in ks:
    a = ml(k)
    if a is None:
        nb = [(j, ml(j)) for j in (k - 1, k + 1) if 0 <= j < NRAW and ml(j) is not None]
        a = np.mean([warp(x, j, k) for j, x in nb], axis=0) if nb else None
    if a is not None: AL[k] = a
    for key in [q for q in FL if min(q) < k - 1]: del FL[key]
miss = [k for k in range(k0, k1 + 1) if k not in AL]
if miss: sys.exit(f'no alpha for raw frames {miss[:6]} (ml_ad.py not done there)')
K9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
def extend(I, a):
    bg = (a < 0.02).astype(np.float32); num = cv2.GaussianBlur(I * bg[..., None], (0, 0), 25); den = cv2.GaussianBlur(bg, (0, 0), 25)[..., None]
    med = np.median(I[bg > 0], axis=0) if bg.sum() > 1000 else np.array([200, 200, 200], np.float32)
    return np.where(den > 0.02, num / np.maximum(den, 1e-4), med)
def only_him(a):
    m = (a > 0.25).astype(np.uint8); n_, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n_ <= 1: return a
    big = 1 + st[1:, cv2.CC_STAT_AREA].argmax(); keep = np.zeros(n_, bool); keep[big] = True
    for i in range(1, n_):   # a strap end or a hand split off by the threshold stays if it is large and not at the top edge
        if i != big and st[i, cv2.CC_STAT_AREA] > 0.02 * st[big, cv2.CC_STAT_AREA] and st[i, cv2.CC_STAT_TOP] > 150: keep[i] = True
    km = keep[lab].astype(np.float32); km = cv2.dilate(km, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
    return a * km
def head_box(a):
    rows = np.where((a > 0.5).sum(1) > 20)[0]; top = int(rows[0]) if len(rows) else 300
    return top, top + 420           # hair top → about the chin
for k in range(k0, k1 + 1):
    for key in [q for q in FL if min(q) < k - 2]: del FL[key]          # keep only the flows still needed (memory: v0 kept them all)
    nb = [AL[k]] + [warp(AL[j], j, k) for j in (k - 1, k + 1) if j in AL]
    a = np.median(np.stack(nb), axis=0) if len(nb) == 3 else AL[k]
    a = np.clip((a.clip(0, 1) - 0.03) / 0.94, 0, 1); a[:90] = 0; a = only_him(a)
    # 2b. the model drops skin that is cream like the cloth (his ear, 7815): grow into warm pixels that touch him.
    #     Cloth: a* ≈ 0, b* 5–8 (neutral); skin and hair: a* 11–17, b* 18–28 (measured, 7815 frame 60).
    lab_ = cv2.cvtColor(raw(k), cv2.COLOR_BGR2LAB).astype(np.float32); A_, B_ = lab_[..., 1] - 128, lab_[..., 2] - 128
    warm = ((A_ > 6) & (B_ > 11)).astype(np.uint8)
    band = cv2.dilate((a > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (81, 81)))
    cand = warm & band & (a < 0.5).astype(np.uint8)
    n_, lab2 = cv2.connectedComponents(cand | (a > 0.5).astype(np.uint8))
    body = np.unique(lab2[a > 0.5]); grow = np.isin(lab2, body[body > 0]) & (cand > 0)
    grow = cv2.morphologyEx(grow.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(np.float32)
    a = np.maximum(a, cv2.GaussianBlur(grow, (0, 0), 1.2))
    top, chin = head_box(a)
    cl = cv2.morphologyEx(a, cv2.MORPH_CLOSE, K9); a[chin:] = np.maximum(a[chin:], cl[chin:])
    I = raw(k).astype(np.float32); Bk = extend(I, a)
    d = np.abs(cv2.GaussianBlur(I, (0, 0), 1.2) - Bk).max(2)
    un = ((a > 0.06) & (a < 0.94)).astype(np.float32)
    keep = np.clip((d - 14) / (42 - 14), 0, 1); zone = np.zeros_like(a); zone[chin:, :] = 1; zone = cv2.GaussianBlur(zone, (0, 0), 12)
    a = a * (1 - un * zone * (1 - keep))
    if n == 'IMG_7820':   # the cloth seen through the Figure 8 loops
        hsv = cv2.cvtColor(raw(k), cv2.COLOR_BGR2HSV).astype(np.float32)
        clothy = ((d < 20) & (hsv[..., 2] > 165) & (hsv[..., 1] < 45) & (a > 0.5)).astype(np.uint8)
        clothy[:chin + 40] = 0
        n_, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(clothy, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))))
        hole = np.zeros_like(a)
        V = hsv[..., 2]; K15 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
        for i in range(1, n_):
            if st[i, cv2.CC_STAT_AREA] <= 350: continue
            x, y, w, h = st[i, :4]; x0, y0, x1, y1 = max(0, x - 12), max(0, y - 12), min(1080, x + w + 12), min(1920, y + h + 12)
            r = (lab[y0:y1, x0:x1] == i).astype(np.uint8); ring = cv2.dilate(r, K15) - r
            if ring.sum() and V[y0:y1, x0:x1][ring > 0].mean() < 105: hole[y0:y1, x0:x1][r > 0] = 1   # ringed by the black strap (the mic is ringed by the pink hoodie)
        hole = cv2.GaussianBlur(cv2.dilate(hole, None), (0, 0), 1.5); a = a * (1 - hole)
    # 7. false holes: small enclosed gaps in the mask whose pixels are dark (trousers or jacket behind a hand, a strap loop
    #    over the jacket) are him, not the cloth: filled. Real gaps (the white cloth between arm and body) stay open.
    hsv_v = cv2.cvtColor(raw(k), cv2.COLOR_BGR2HSV)[..., 2]
    m_ = (a < 0.5).astype(np.uint8); n_, lab3, st3, _ = cv2.connectedComponentsWithStats(m_)
    for i in range(1, n_):
        x, y, w, h, ar = st3[i]
        if ar > 2500 or x == 0 or y == 0 or x + w >= 1080 or y + h >= 1920: continue
        if np.median(hsv_v[lab3 == i]) < 150: a[cv2.dilate((lab3 == i).astype(np.uint8), None, iterations=2) > 0] = 1.0
    A = a[..., None]
    Fc = np.clip((I - (1 - A) * Bk) / np.maximum(A, 0.12), 0, 255)
    edge = cv2.GaussianBlur(((a > 0.01) & (a < 0.985)).astype(np.float32), (0, 0), 1.0)[..., None]
    Fc = I * (1 - edge) + Fc * edge
    cv2.imwrite(f'{OUT}/{k:05d}.png', np.dstack([Fc.clip(0, 255), a * 255]).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 3])
print('matte', n, k0, k1, 'done', flush=True)
