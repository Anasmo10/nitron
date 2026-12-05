# Nitron ad — the push + pull bundle (wrist wraps + Figure 8 Strap + gift)

# v3 — Meta safe zone, product in the middle, liquid glass, music (client, 5 Dec)

Client: «ما بيصير نحط البرودكت out of the box… خارج النقاط الخضراء تبع الميتا ادز… وقت ذكر المنتج يطلع المنتج، بس ما بدي اياه
يطلع على طرف الشاشة… هوك واضح… نفرغ خلفية المنتج، الليكويد جلاس بشكل أفضل… ساوند افكت وباك جراوند ميوزك».
- **Safe zone (Meta 9:16 ads):** top 14 %, bottom 35 %, sides 6 % → x 65–1015, y 269–1248. v2 broke it: captions at y 1390 and
  the product cards against the right edge. v3 keeps everything in x 110–970, y 300–1225 (hook, captions at y 1170, cards,
  price, end card). Sources: Meta's 2026 unified 9:16 safe zone as summarised by billo.app and adsuploader.com; the Ads Manager
  safe-zone overlay is the final check.
- **Product centred:** Ahmad is centred all through (`base_v3.py`); each product rises on his chest, on the word that names it,
  then leaves so his hands show the real one (wrap 5.93–8.16, straps 10.08–12.60). The bundle builds in a row on his chest.
- **Liquid glass:** the kit's `glassPane` (blur + slight magnification of the picture behind, top sheen, lit edge). The picture is
  drawn into the page, so `render_v3.js` writes full frames (no overlay pass). Products are the client's cut-out photos on light glass.
- **Hook:** starts on his first word with the camera already pulling out (z 1.62 → 1.30 in 0.44 s), his question as a big glass
  headline (84 px), impact + whoosh. Hook 2 «قطعتين لكل تمرين / من نايترون», hook 3 «عرض لفترة محدودة / قطعتين + هدية» (only
  0–3.9 s differs). Never «الدفع والسحب» in a headline: the client read it as payment/withdrawal.
- **Sound:** `music_ad.py` (128 BPM, D minor, bar 8 = 15.00 s = the offer, hit on the end card), 15 LU under the voice, 6 dB
  ducking, effects on every graphic (`sound_v3.json`). Delivered: `nitron-ad-bundle-v3-MAIN.mp4`, `-hook2-two-pieces`,
  `-hook3-offer` (23.77 s, −14.5 LUFS, −1.5 dBTP).

# v2 — the natural edit (client, 4–5 Dec), replaces the three-hook version

Client on v1: «No, I want a natural video with motion graphics. As soon as the product is mentioned you should show the product
it's being talked about. Don't put breaks at the beginning (يوم الدفع / يوم السحب), that's wrong», then «انت ملخبط بين اللقطات…
بيبدا الفيديو هيك: حابب تحسّن أداءك وترفع جودة تمرينك؟ هالعرض أكيد إلك. قطعتين معك بكل تمرين».
- **His takes in the order he recorded them** (7811 → 7812 → 7815 → 7820 → 7826): it is one continuous message. v1 had moved
  «هالعرض أكيد إلك» to the end and put 7812 under the end card. Corrected transcript: 7811 «حابب تحسّن أداءك وترفع جودة تمرينك؟
  هالعرض أكيد إلك», 7812 «قطعتين معك بكل تمرين» (Whisper had «بتحسّن…» and «وعنّا معك…»).
- **No constructed opening**: no split screen, no value-math board, no macro; it starts on his first word (0.10 s).
- **The product appears on the word that names it**: «قطعتين» → both pieces; «مشدّ المعصم» → the wrap card; «Figure 8 Strap» →
  the straps card; «البكج» → the bundle builds (wrap, straps), «هدية» → the gift, «بسعر خاص» / «لفترة محدودة» → the price band.
  The cards come from the right; from «قطعتين» on the camera keeps him left of centre so nothing covers him.
- **Logo (5 Dec):** the client sent their end card; the NITRON wordmark + «Fitness STORE» were cut out of it (black →
  transparent, the «FIGURE 8 STRAP» line left out) to `ov/assets/logo.png` (not committed) and replace the typed name on
  the end card. The purple glow moved down under the button so the logo sits on black, as on the client's card (on the
  glow the purple «n» of «Fitness» disappeared).
- One video (22.87 s): `base_nat.py`, `ov/ov_nat.html`, `voice_nat.py`, `sound/sound_natural.json`, `assemble_nat.sh`.


Paid social ad (Instagram / Facebook, 9:16) built from five takes of Ahmad (IMG_7811, 7812, 7815, 7820, 7826, 4 Dec 2026).
Scripts only in this folder; the footage and renders stay out of the public repo.

## What the takes say (transcribed from his voice)
| Take | His line | On camera |
|---|---|---|
| 7811 | «بتحسّن أداءك وبترفع جودة تمرينك… هالعرض أكيد إلك» | talking |
| 7812 | «وعنّا معك بكل تمرين» | talking |
| 7815 | «مشدّ المعصم هو أهم قطعة بتمرين الدفع، بيعطيك ثبات وحماية أكبر» | holds and wears the wrist wraps |
| 7820 | «الـ Figure 8 Strap أكتر قطعة طلباً بتمارين السحب، إلو كتير استعمالات أهمها بتمارين الضهر» | holds the straps |
| 7826 | «ومع البكج من نايترون منضيف هدية عشوائية، وهاد كله بسعر خاص لفترة محدودة» | talking |

## Creative direction
- **The repeated pattern this ad avoids:** every earlier video opened on Ahmad's face under a big headline or question
  (reels, F8), or on a dark slow-motion build into a purple motion graphic (Injury Breakdown). This ad opens on the
  **products**, in real time, with no slow motion and no logo intro.
- **One selling message:** «بكج واحد لأيام الدفع والسحب» — the wraps for push days, the Figure 8 Strap for pull and back
  days, plus a random gift, at a special price for a limited time.
- **Audience:** someone who has never heard of Nitron; the product and the reason to care are on screen by 1.2 s.
- **Background:** Ahmad cut out frame by frame and placed in a dark Nitron studio (black, purple glow behind his head).

## Client notes (4 Dec)
- **Product images are the client's photos, never frames cut from the video** («do not cut a frame from the video and add
  to the video again»). Used: the real BIMute wrap photo (`prod/wrap_real.png`, cut out of its grey surface, the thumb
  loop's hole carved) and the black Figure 8 Strap photo (`prod/straps.png`). They sit on light tiles: black products
  disappear on the dark studio. The red Figure 8 photo is not used (not in the footage, no colour claim made).
- **Background:** first «don't clean the background», then «clean it» → two samples (light studio / dark Nitron studio),
  client chose the dark one, «be very careful about cutting Ahmad».

## Cut-out (careful, for a dark backdrop)
- BiRefNet-portrait on every second raw frame (`ml_ad.py`, ~17 s/frame here), flow fill + flow-compensated 3-frame median,
  only the pieces joined to him (the curtain rod at the top is dropped), cracks closed below the chin, unsure edge pixels
  decided by colour against the cloth, Figure 8 loops carved where ringed by the black strap (not the grey mic, ringed by
  pink), cloth colour taken out of every edge pixel (`matte_ad.py`).
- **Skin grow:** warm pixels (a* > 6, b* > 11) touching him are added back (the cloth is neutral: a* ≈ 0, b* 5–8).
- **No rim light** (`relight.py --no-rim`): the kit's lilac rim read as a glowing halo outside his jacket on the dark studio.
- **Memory:** the matte's flow cache must be bounded; v0 kept every flow and the model process was killed (15 GB limit).
- **OpenCV 5 has no Haar cascade** (`relight.py` needs it): use `opencv-python-headless<5`.
- Inspect with `qa_matte.py` (hair and hands at 1:1 on the studio) and a fixed crop on the fastest move (7815 fist, frames 108–144).

## Structure (20.93 s, all five takes)
| Reel s | Take (source s) | Picture | On screen |
|---|---|---|---|
| 0.00–2.60 | hook (varies) + voice 7811 0.18–2.78 | see hooks | see hooks |
| 2.60–6.75 | 7815 0.80–4.95 | medium; punch-in on his wrapped wrist at «بيعطيك ثبات» | swing tag «مشدّ المعصم / لتمارين الدفع»; captions |
| 6.75–11.68 | 7820 1.10–1.92 + 2.34–6.45 (his 0.5 s pause cut, hidden by a punch-in on the straps) | medium → straps close → wide | swing tag «Figure 8 Strap / لتمارين السحب والضهر»; captions |
| 11.68–16.60 | 7826 2.38–7.30 | slow push-in | offer card builds on his words: مشدّ معصم + Figure 8 Strap + هدية عشوائية · «سعر خاص · لفترة محدودة» |
| 16.60–17.91 | 7811 2.74–4.05 | punch-in, he points at the viewer | caption «هالعرض أكيد إلك» |
| 17.91–20.93 | 7812 0.62–2.60 (voice) | end card | NITRON · bundle thumbnails · **«اطلب البكج برسالة»** · @nitron.sport · «سعر خاص · لفترة محدودة» |

## Hooks (only 0–2.60 s changes; same voice line in all three, so the test isolates the picture)
- **A — split screen (primary):** top half = the wraps, bottom half = the straps, both live; «يوم الدفع» / «يوم السحب»,
  then «بكج واحد للتنين» on the seam; the halves part into the first shot. Angle: one bundle covers the whole week.
- **B — value math:** the two product photos + a gift tile: «مشدّ معصم + Figure 8 Strap + هدية = بكج واحد بسعر خاص».
  Angle: the deal.
- **C — macro pull-out:** starts tight on the wrap in his hand, follows it to his raised wrapped fist, pulls out;
  «ثبات لرسغك / بكل تمرين دفع». Angle: the product up close.

## Claims
Only what Ahmad says on camera. No price, discount or stock number is shown (none was given). On-screen labels use
«ثبات» for the wraps, not «حماية» (no study shows wraps prevent injury); his voice is kept as recorded.

## Delivered (4 Dec) — `deliver-v2/`
- `nitron-ad-bundle-A-split-screen-PRIMARY.mp4` (hook A, the one to run first), `nitron-ad-bundle-B-value-math.mp4`,
  `nitron-ad-bundle-C-wrap-closeup.mp4`: identical from 2.60 s on, so a test isolates the hook.
- Checks: 628 frames, 30 fps, 20.93 s each; A −14.5 LUFS / −1.3 dBTP, B −14.7 / −1.2, C −14.5 / −1.3. Every caption,
  tag and card sits between y 230 and 1480 and clear of the right-hand buttons. Hook C v2: the wrap was half under the
  text in the opening close-up → the camera sits lower so the wrap is in the upper half, brackets on it.
- **CTA:** Instagram DM (client). In Ads Manager use the «Send Message» button to Instagram Direct; the end card reads
  «اطلب البكج برسالة» + @nitron.sport.
- **Logo:** not received (the old file was lost in the reset and the web/Instagram CDN is blocked here) → the end card sets
  NITRON in type. Swap in the logo when the client sends it (end card only, `ov/ov.html` endcard()).

## Export
H.264 High 4.1, 1080×1920, 30 fps, yuv420p BT.709, CRF 17 (max 10 Mb/s), AAC 48 kHz 192 kb/s stereo, faststart;
integrated loudness −14 LUFS, true peak ≤ −1.3 dBTP. Captions are burned in (works muted).

## Audio licensing
Voice: Ahmad's own recording. Music and every effect are synthesised in code by `nitron-kit/sound.py` (no samples, no
third-party tracks), so the soundtrack is cleared for paid use. The client's own Nitron track was not used (it was lost
in the session reset; if used later, the client must confirm ad rights).

## Files
`base.py` (picture), `ml_ad.py` + `matte_ad.py` + `person.sh` (cut-out), `ov/ov.html` + `ov/render_ov.js` (graphics),
`voice_ad.py` (voice), `sound.json` per hook (effects), `assemble.sh` (mix, loudness, encode), `qa_matte.py` (edge check).
