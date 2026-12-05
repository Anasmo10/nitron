"""Nitron bundle ad v2 — the natural edit (client, 4 Dec: «a natural video with motion graphics; as soon as the product is
mentioned show it; no breaks at the beginning»). His takes in the order he recorded them (client, 5 Dec: «بيبدا الفيديو: حابب تحسّن أداءك وترفع جودة تمرينك؟ هالعرض أكيد إلك.
قطعتين معك بكل تمرين»), cut only in his pauses, Ahmad cut out
on the dark Nitron studio. When a product card is on screen the camera eases a little to the right so he sits left of centre
and the card has room. python3 base_nat.py [first last] → base_nat/NNNNN.jpg (frames 0–685, 22.87 s)."""
import cv2, numpy as np, os, sys
sys.path.insert(0, '/home/user/work/ad1'); import base
OUT = '/home/user/work/ad1/base_nat/'; FPS = 30; TOTAL_F = 686
R, L = 540, 630          # camera x: him centred / him left of centre (a card on the right)
# (reel start, reel end, clip, src at reel start, camera keys in SRC seconds: (s, cx, cy, z))
SECTIONS = [
    (0.00, 3.87, 'IMG_7811', 0.18, [(0.18, R, 900, 1.30), (4.05, R, 900, 1.33)]),   # «حابب تحسّن أداءك وترفع جودة تمرينك؟ هالعرض أكيد إلك»
    (3.87, 5.85, 'IMG_7812', 0.62, [(0.62, R, 870, 1.38), (0.66, R, 870, 1.38), (1.06, L, 870, 1.40), (2.60, L, 870, 1.42)]),   # «قطعتين»: the two pieces on the right
    (5.85, 10.00, 'IMG_7815', 0.80, [(0.80, L, 900, 1.30), (4.95, L, 900, 1.34)]),   # «مشدّ المعصم» (a card is on the right from «قطعتين» on: he stays left)
    (10.00, 10.82, 'IMG_7820', 1.10, [(1.10, L, 900, 1.30), (1.92, L, 900, 1.32)]),  # «Figure 8 Strap»
    (10.82, 14.93, 'IMG_7820', 2.34, [(2.34, L, 900, 1.38), (6.45, L, 900, 1.42)]),                                              # his pause cut: a closer frame hides it
    (14.93, 19.85, 'IMG_7826', 2.38, [(2.38, L, 880, 1.30), (7.30, L, 880, 1.36)]),   # «البكج»
    (19.85, 23.00, 'IMG_7826', 7.30, [(7.30, L, 880, 1.36)]),                                                                    # under the end card
]
def frame(f):
    t = f / FPS
    for t0, t1, clip, s0, keys in SECTIONS:
        if t0 - 1e-6 <= t < t1:
            s = s0 + (t - t0); cx, cy, z = base.lerpk(keys, s); return base.view(base.fr(clip, s), cx, cy, z)
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); rng = range(0, TOTAL_F)
    if len(sys.argv) > 2: rng = range(int(sys.argv[1]), int(sys.argv[2]) + 1)
    for f in rng: cv2.imwrite(f'{OUT}{f:05d}.jpg', frame(f), [cv2.IMWRITE_JPEG_QUALITY, 94])
    print('base_nat', len(rng), 'frames')
