"""Nitron bundle ad — cut-out pass 1: BiRefNet-portrait on every second raw frame (1080×1920 as shot) of each range that
is on screen, plus each range's last frame. Alpha stays in raw space: ml/<clip>/NNNN.png. Skips frames already done.
python3 ml_ad.py [clip ...]     (extra raw frame numbers can be forced with clip:k,k,k)"""
import os, sys, time, numpy as np, cv2, onnxruntime as ort
B = '/home/user/work/ad1'
RANGES = {'IMG_7815': (0.45, 4.97), 'IMG_7820': (1.05, 6.47), 'IMG_7826': (2.30, 8.25), 'IMG_7811': (0.10, 4.08), 'IMG_7812': (0.55, 2.65)}   # v2 natural order: all of 7811 and 7812 on screen
so = ort.SessionOptions(); so.intra_op_num_threads = 4; so.enable_cpu_mem_arena = False; so.enable_mem_pattern = False
s = ort.InferenceSession('/root/.rembg/models/birefnet-portrait.onnx', so, providers=['CPUExecutionProvider']); inp = s.get_inputs()[0].name
mean, std = np.array([0.485, 0.456, 0.406], np.float32), np.array([0.229, 0.224, 0.225], np.float32)
jobs = []
for arg in (sys.argv[1:] or list(RANGES)):
    if ':' in arg: n, ks = arg.split(':'); jobs += [(n, int(k)) for k in ks.split(',')]; continue
    t0, t1 = RANGES[arg]; last = len(os.listdir(f'{B}/raw/{arg}')) - 1
    k0, k1 = int(round(t0 * 29.97)) // 2 * 2, min(last, int(round(t1 * 29.97)))
    jobs += [(arg, k) for k in sorted(set(list(range(k0, k1 + 1, 2)) + [k1]))]
T = time.time(); done = 0
for n, k in jobs:
    os.makedirs(f'{B}/ml/{n}', exist_ok=True); o = f'{B}/ml/{n}/{k:04d}.png'
    if os.path.exists(o): continue
    im = cv2.imread(f'{B}/raw/{n}/{k:04d}.jpg'); h, w = im.shape[:2]
    x = cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2RGB), (1024, 1024), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    p = s.run(None, {inp: ((x - mean) / std).transpose(2, 0, 1)[None]})[0][0, 0]; p = 1 / (1 + np.exp(-p)) if p.min() < 0 or p.max() > 1 else p
    al = cv2.resize(p.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    cv2.imwrite(o + '.tmp.png', (al * 255 + 0.5).astype(np.uint8)); os.replace(o + '.tmp.png', o); done += 1
    if done % 10 == 1: print(f'{n} {k}: {done}/{len(jobs)} done, {(time.time() - T) / done:.1f}s/frame', flush=True)
print('ML DONE', flush=True)
