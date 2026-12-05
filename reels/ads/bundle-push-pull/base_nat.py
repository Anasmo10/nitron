"""Nitron bundle ad v2 — the natural edit (client, 4 Dec: «a natural video with motion graphics; as soon as the product is
mentioned show it; no breaks at the beginning»). His takes in the order he recorded them (client, 5 Dec: «بيبدا الفيديو: حابب تحسّن أداءك وترفع جودة تمرينك؟ هالعرض أكيد إلك.
قطعتين معك بكل تمرين»), cut only in his pauses, Ahmad cut out
on the dark Nitron studio. When a product card is on screen the camera eases a little to the right so he sits left of centre
and the card has room. python3 base_nat.py [first last] → base_nat/NNNNN.jpg (frames 0–685, 22.87 s)."""
import cv2, numpy as np, os, sys
sys.path.insert(0, '/home/user/work/ad1'); import base
OUT = '/home/user/work/ad1/base_nat/'; FPS = 30; TOTAL_F = 713   # 23.77 s
R, L = 540, 630          # camera x: him centred / him left of centre (a card on the right)
# (reel start, reel end, clip, src at reel start, camera keys in SRC seconds: (s, cx, cy, z))
SECTIONS = [
    (0.00, 3.87, 'IMG_7811', 0.18, [(0.18, R, 900, 1.30), (4.05, R, 900, 1.33)]),   # «حابب تحسّن أداءك وترفع جودة تمرينك؟ هالعرض أكيد إلك»
    (3.87, 5.85, 'IMG_7812', 0.62, [(0.62, R, 870, 1.38), (0.66, R, 870, 1.38), (1.06, L, 870, 1.40), (2.60, L, 870, 1.42)]),   # «قطعتين»: the two pieces on the right
    (5.85, 10.00, 'IMG_7815', 0.80, [(0.80, L, 900, 1.30), (4.95, L, 900, 1.34)]),   # «مشدّ المعصم» (a card is on the right from «قطعتين» on: he stays left)
    (10.00, 10.82, 'IMG_7820', 1.10, [(1.10, L, 900, 1.30), (1.92, L, 900, 1.32)]),  # «Figure 8 Strap»
    (10.82, 14.93, 'IMG_7820', 2.34, [(2.34, L, 900, 1.38), (6.45, L, 900, 1.42)]),                                              # his pause cut: a closer frame hides it
    (14.93, 20.75, 'IMG_7826', 2.38, [(2.38, L, 880, 1.30), (8.20, L, 880, 1.37)]),   # «البكج… هدية… بسعر خاص لفترة محدودة. اطلبه هلّق» (v2.1: his CTA kept, client 5 Dec)
    (20.75, 24.00, 'IMG_7826', 8.20, [(8.20, L, 880, 1.37)]),                                                                    # under the end card
]
OPEN_L = [(0.18, L, 900, 1.30), (4.05, L, 900, 1.33)]   # versions 2 and 3: a card is on the right from the first frame, so he starts left
def frame(f, open_left=False):
    t = f / FPS
    for t0, t1, clip, s0, keys in SECTIONS:
        if open_left and clip == 'IMG_7811': keys = OPEN_L
        if t0 - 1e-6 <= t < t1:
            s = s0 + (t - t0); cx, cy, z = base.lerpk(keys, s); return base.view(base.fr(clip, s), cx, cy, z)
if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; ol = '--left' in sys.argv
    out = OUT.rstrip('/') + ('L/' if ol else '/'); os.makedirs(out, exist_ok=True)
    rng = range(0, 117) if ol else range(0, TOTAL_F)            # --left: only the opening (7811) differs
    if len(args) > 1: rng = range(int(args[0]), int(args[1]) + 1)
    for f in rng: cv2.imwrite(f'{out}{f:05d}.jpg', frame(f, ol), [cv2.IMWRITE_JPEG_QUALITY, 94])
    print(out, len(rng), 'frames')
