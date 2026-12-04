"""Cut-out inspection: python3 qa_matte.py <clip> <out.jpg> k k k …  — each row: the frame on the dark studio (half size),
the hair at 1:1, and a 1:1 window on the hands/product (largest moving area below the chin)."""
import sys, cv2, numpy as np
sys.path.insert(0, '/home/user/work/ad1'); import base
n, out = sys.argv[1], sys.argv[2]; ks = [int(x) for x in sys.argv[3:]]
rows = []
for k in ks:
    im = cv2.imread(f'/home/user/work/ad1/cc/{n}/{k:05d}.png', cv2.IMREAD_UNCHANGED).astype(np.float32); a = im[..., 3:] / 255
    bg = base.backdrop(1080, 1920, 540, 700, 1.0); comp = np.clip(im[..., :3] * a + bg * (1 - a), 0, 255).astype(np.uint8)
    rows_ = np.where((a[..., 0] > 0.5).sum(1) > 20)[0]; top = int(rows_[0]) if len(rows_) else 300
    cols = np.where(a[top + 60, :, 0] > 0.5)[0]; cx = int(cols.mean()) if len(cols) else 540
    hair = comp[max(0, top - 60):max(0, top - 60) + 380, int(np.clip(cx - 260, 0, 560)):int(np.clip(cx - 260, 0, 560)) + 520]
    # hands/product: where the alpha edge is busiest below the chin
    ed = cv2.Canny((a[..., 0] * 255).astype(np.uint8), 40, 120).astype(np.float32); ed[:top + 420] = 0
    s = cv2.boxFilter(ed, -1, (520, 520)); y, x = np.unravel_index(s.argmax(), s.shape)
    y0, x0 = int(np.clip(y - 260, 0, 1400)), int(np.clip(x - 260, 0, 560)); hand = comp[y0:y0 + 520, x0:x0 + 520]
    full = cv2.resize(comp, (292, 520), interpolation=cv2.INTER_AREA)
    hair = cv2.resize(hair, (520, 380)); hair = cv2.copyMakeBorder(hair, 0, 140, 0, 0, cv2.BORDER_CONSTANT, value=(40, 40, 40))
    r = np.hstack([full, hair, hand]); cv2.putText(r, f'{n} {k}', (8, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2); rows.append(r)
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90]); print(out)
