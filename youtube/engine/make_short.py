#!/usr/bin/env python3
"""
Rushkar Technology – YouTube Shorts maker.

    python3 engine/make_short.py scripts/2026-12-07.json videos/2026-12-07.mp4

Input: a script JSON (see scripts/EXAMPLE.json). Output: a 1080x1920, 30 fps MP4 with
  - an AI voice-over (Kokoro TTS, runs offline, Apache-2.0 model)
  - big animated headlines, stats, bullet lists and code cards per scene
  - word-by-word captions synced to the voice
  - a progress bar, Rushkar branding and an end card
  - a soft generated music bed (no copyrighted music)
Needs: python3, ffmpeg, pip packages kokoro-onnx soundfile numpy pillow, and the model files
(engine/setup.sh downloads them into ./models).
"""
import json, math, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1080, 1920, 30
SR = 24000
F = lambda n, s: ImageFont.truetype(os.path.join(ROOT, 'fonts', n), s)
NAVY, BLUE, CYAN, WHITE, MUTED, YELLOW = (11, 12, 36), (2, 91, 198), (25, 181, 217), (255, 255, 255), (170, 176, 210), (255, 214, 64)

# ------------------------------------------------------------------ voice
def load_audio(path, base):
    """Decode any audio/video file's sound to mono float32 at SR with ffmpeg."""
    path = path if os.path.isabs(path) else os.path.join(base, path)
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

def tts(scenes, voice, speed, base='.'):
    """Per scene: the sound of 'video' (presenter clip), else 'audio' (a pre-made voice file,
    e.g. the cloned CTO voice from Higgsfield), else offline Kokoro TTS."""
    k = None
    clips = []
    for sc in scenes:
        txt = sc['say'].strip()
        if sc.get('video') or sc.get('audio'):
            audio = load_audio(sc.get('video') or sc['audio'], base)
        else:
            if k is None:
                from kokoro_onnx import Kokoro
                k = Kokoro(os.path.join(ROOT, 'models', 'kokoro-v1.0.int8.onnx'), os.path.join(ROOT, 'models', 'voices-v1.0.bin'))
            audio, sr = k.create(txt, voice=voice, speed=speed, lang='en-us')
            assert sr == SR
            audio = np.asarray(audio, dtype=np.float32)
        if sc.get('video'):
            # presenter clip: keep the start (lip sync) but cut trailing silence so the scene ends on the last word
            nz = np.where(np.abs(audio) > 0.01)[0]
            if len(nz): audio = audio[: min(len(audio), nz[-1] + int(SR * 0.25))]
            clips.append(audio); continue
        # trim leading/trailing silence, keep a short breath
        nz = np.where(np.abs(audio) > 0.01)[0]
        if len(nz): audio = audio[max(0, nz[0] - 600): nz[-1] + 1200]
        clips.append(audio)
    return clips

def word_times(text, dur):
    """Approximate per-word timing by syllable-ish weight (good enough for captions)."""
    words = text.split()
    wts = [max(1.0, len(re.sub(r'[^A-Za-z0-9]', '', w)) * 0.9 + (2.5 if re.search(r'[.,!?;:]$', w) else 0)) for w in words]
    tot = sum(wts); t = 0; out = []
    for w, x in zip(words, wts):
        d = dur * x / tot; out.append((w, t, t + d)); t += d
    return out

def music_bed(n):
    """Soft ambient pad generated from sine waves (royalty free by construction)."""
    t = np.arange(n) / SR
    chords = [[220.0, 277.18, 329.63], [196.0, 246.94, 293.66], [174.61, 220.0, 261.63], [196.0, 246.94, 329.63]]
    out = np.zeros(n, np.float32); seg = int(SR * 4)
    for i in range(0, n, seg):
        ch = chords[(i // seg) % 4]; j = np.arange(min(seg, n - i)); tt = j / SR
        env = np.minimum(1, tt / 1.2) * np.minimum(1, (len(j) / SR - tt) / 1.2 + 0.05)
        s = sum(np.sin(2 * np.pi * f * tt) * (0.5 if k else 0.7) for k, f in enumerate(ch))
        s += 0.25 * np.sin(2 * np.pi * ch[0] / 2 * tt)
        out[i:i + len(j)] += (s * env).astype(np.float32)
    # gentle pulse
    out *= (0.85 + 0.15 * np.sin(2 * np.pi * 2.0 * t)).astype(np.float32)
    return out / (np.max(np.abs(out)) + 1e-6) * 0.07

# ------------------------------------------------------------------ drawing helpers
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0.0, min(1.0, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def wrap(draw, text, font, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def fit_font(draw, text, name, maxw, maxh, start, minsize=48, spacing=1.08):
    s = start
    while s > minsize:
        f = F(name, s); lines = wrap(draw, text, f, maxw)
        if len(lines) * s * spacing <= maxh and all(draw.textlength(l, font=f) <= maxw for l in lines): return f, lines
        s -= 6
    f = F(name, minsize); return f, wrap(draw, text, f, maxw)

def make_bg():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    base = np.zeros((H, W, 3), np.float32)
    top, bot = np.array([14, 16, 48]), np.array([4, 5, 18])
    base[:] = (top * (1 - y[..., None]) + bot * y[..., None])
    img = Image.fromarray(base.astype(np.uint8))
    d = ImageDraw.Draw(img, 'RGBA')
    for gx in range(0, W, 90): d.line([(gx, 0), (gx, H)], fill=(255, 255, 255, 10), width=1)
    for gy in range(0, H, 90): d.line([(0, gy), (W, gy)], fill=(255, 255, 255, 10), width=1)
    return img

def glow_layer(t):
    """Two slow moving colour glows (pre-blurred small, then upscaled for speed)."""
    s = 8; im = Image.new('RGB', (W // s, H // s), (0, 0, 0)); d = ImageDraw.Draw(im)
    for (cx, cy, r, col, sp) in [(0.2, 0.25, 60, BLUE, 0.13), (0.85, 0.7, 70, CYAN, 0.09), (0.5, 1.0, 80, (80, 40, 160), 0.07)]:
        x = (cx + 0.12 * math.sin(t * sp * 6.28)) * W / s; yy = (cy + 0.08 * math.cos(t * sp * 5.0)) * H / s
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=col)
    im = im.filter(ImageFilter.GaussianBlur(26)).resize((W, H), Image.BILINEAR)
    return im

# ------------------------------------------------------------------ scene renderers
def draw_brand(d, t, total, brand):
    d.rounded_rectangle([60, 70, 60 + 18, 70 + 18], 5, fill=CYAN)
    d.text((92, 62), brand['name'], font=F('Inter-Bold.otf', 34), fill=WHITE)
    # progress bar
    d.rounded_rectangle([60, 120, W - 60, 128], 4, fill=(255, 255, 255, 40))
    d.rounded_rectangle([60, 120, 60 + (W - 120) * min(1, t / total), 128], 4, fill=CYAN)

def draw_scene(img, d, sc, lt, sdur):
    """lt = local time inside the scene."""
    a = ease(lt / 0.45); pop = back(lt / 0.5)
    kind = sc.get('kind', 'point')
    top = 300
    if sc.get('tag'):
        tf = F('Inter-Bold.otf', 34); tw = d.textlength(sc['tag'].upper(), font=tf)
        x0 = 80 - (1 - a) * 60
        d.rounded_rectangle([x0, top, x0 + tw + 48, top + 64], 32, fill=BLUE + (int(255 * a),))
        d.text((x0 + 24, top + 13), sc['tag'].upper(), font=tf, fill=(255, 255, 255, int(255 * a)))
        top += 110
    if kind == 'stat' and sc.get('big'):
        bf = F('InterDisplay-Black.otf', int(300 * (0.6 + 0.4 * pop)))
        bw = d.textlength(sc['big'], font=bf)
        d.text(((W - bw) / 2, top + 20), sc['big'], font=bf, fill=YELLOW + (int(255 * a),))
        top += 360
    head = sc.get('head', '')
    if head:
        hf, lines = fit_font(d, head, 'InterDisplay-Black.otf', W - 160, 520 if kind != 'stat' else 300, 128 if kind == 'hook' else 104)
        y = top + (1 - a) * 80
        for i, l in enumerate(lines):
            la = ease((lt - i * 0.08) / 0.4)
            hl = sc.get('highlight', '')
            col = YELLOW if (hl and hl.lower() in l.lower()) else WHITE
            d.text((80, y), l, font=hf, fill=col + (int(255 * la),))
            y += hf.size * 1.06
        top = y + 30
    if sc.get('sub'):
        sf = F('Inter-SemiBold.otf', 46)
        for l in wrap(d, sc['sub'], sf, W - 160):
            d.text((80, top), l, font=sf, fill=MUTED + (int(255 * ease((lt - 0.25) / 0.4)),)); top += 62
        top += 20
    if sc.get('bullets'):
        bf = F('Inter-Bold.otf', 54); n = len(sc['bullets'])
        for i, b in enumerate(sc['bullets']):
            appear = (sdur * 0.75) * i / max(1, n)
            ba = ease((lt - appear) / 0.35)
            if ba <= 0: continue
            x = 80 + (1 - ba) * 120
            d.rounded_rectangle([x, top, W - 80, top + 120], 28, fill=(255, 255, 255, int(22 * ba)), outline=(255, 255, 255, int(40 * ba)), width=2)
            d.ellipse([x + 34, top + 42, x + 70, top + 78], fill=CYAN + (int(255 * ba),))
            d.text((x + 52, top + 60), str(i + 1), font=F('Inter-Bold.otf', 26), fill=NAVY, anchor='mm')
            lines = wrap(d, b, bf, W - 80 - x - 120)
            d.text((x + 96, top + 30), lines[0], font=bf, fill=WHITE + (int(255 * ba),))
            top += 140
    if sc.get('code'):
        cf = F('DejaVuSansMono-Bold.ttf', 40); lines = sc['code'].split('\n')[:9]
        hh = 70 + len(lines) * 56
        ca = ease((lt - 0.2) / 0.4)
        d.rounded_rectangle([70, top, W - 70, top + hh], 26, fill=(6, 8, 26, int(235 * ca)), outline=(255, 255, 255, int(40 * ca)), width=2)
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): d.ellipse([100 + i * 40, top + 24, 122 + i * 40, top + 46], fill=c + (int(255 * ca),))
        shown = int(len(sc['code']) * ease((lt - 0.3) / max(0.6, sdur * 0.6)))
        cnt = 0
        for i, l in enumerate(lines):
            part = l[:max(0, shown - cnt)]; cnt += len(l) + 1
            d.text((106, top + 70 + i * 56), part, font=cf, fill=(140, 220, 255, int(255 * ca)))
        top += hh + 30
    return top

def draw_captions(d, words, lt):
    """Word-by-word captions, current word highlighted, 3-4 words per chunk."""
    if not words: return
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 4 or re.search(r'[.,!?]$', w[0]): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    ch = next((c for c in chunks if c[0][1] <= lt < c[-1][2] + 0.05), None)
    if ch is None: ch = chunks[-1] if lt >= chunks[-1][-1][2] else chunks[0]
    f = F('InterDisplay-ExtraBold.otf', 74)
    text = ' '.join(w[0] for w in ch)
    tw = d.textlength(text, font=f)
    if tw > W - 120: f = F('InterDisplay-ExtraBold.otf', 60); tw = d.textlength(text, font=f)
    x = (W - tw) / 2; y = H - 520
    d.rounded_rectangle([x - 36, y - 22, x + tw + 36, y + f.size + 28], 30, fill=(0, 0, 0, 150))
    for w, s, e in ch:
        on = s <= lt < e + 0.03
        ww = d.textlength(w + ' ', font=f)
        if on: d.rounded_rectangle([x - 8, y - 6, x + d.textlength(w, font=f) + 8, y + f.size + 10], 14, fill=BLUE)
        d.text((x, y), w, font=f, fill=YELLOW if on and False else WHITE)
        x += ww

def draw_end(d, lt, brand):
    a = ease(lt / 0.5)
    f1 = F('InterDisplay-Black.otf', 96); f2 = F('Inter-SemiBold.otf', 48)
    for i, l in enumerate(['Follow for', 'daily tech']):
        tw = d.textlength(l, font=f1); d.text(((W - tw) / 2, 640 + i * 110 + (1 - a) * 60), l, font=f1, fill=WHITE + (int(255 * a),))
    tw = d.textlength(brand['url'], font=f2)
    d.rounded_rectangle([(W - tw) / 2 - 40, 930, (W + tw) / 2 + 40, 1020], 45, fill=BLUE + (int(255 * a),))
    d.text(((W - tw) / 2, 948), brand['url'], font=f2, fill=WHITE + (int(255 * a),))

# ------------------------------------------------------------------ presenter clip
class ClipFrames:
    """Streams a presenter video (e.g. Higgsfield talking head) as 1080x1920 RGB frames at FPS."""
    def __init__(self, path):
        vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}'
        self.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', path, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                                  stdout=subprocess.PIPE)
        self.last = None
    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = Image.frombytes('RGB', (W, H), b)
        return self.last

def draw_presenter(img, d, sc, lt):
    """Presenter scene: face stays clear in the top half; headline sits over the chest,
    name card below it, captions in their usual place."""
    a = ease(lt / 0.45)
    shade = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(shade)
    for y in range(780, H):
        sd.line([(0, y), (W, y)], fill=(5, 6, 20, int(200 * min(1, (y - 780) / 260))))
    img.alpha_composite(shade)
    if sc.get('tag'):
        tf = F('Inter-Bold.otf', 34); tw = d.textlength(sc['tag'].upper(), font=tf)
        d.rounded_rectangle([80, 840, 80 + tw + 40, 900], 30, fill=BLUE + (int(255 * a),))
        d.text((100, 850), sc['tag'].upper(), font=tf, fill=WHITE + (int(255 * a),))
    if sc.get('head'):
        f, lines = fit_font(d, sc['head'], 'InterDisplay-Black.otf', W - 160, 230, 104)
        y = 925 + (1 - a) * 40
        hl = sc.get('highlight', '')
        for i, l in enumerate(lines):
            col = YELLOW if (hl and hl.lower() in l.lower()) or (not hl and i) else WHITE
            d.text((80, y + i * f.size * 1.06), l, font=f, fill=col + (int(255 * a),))
    name, role = sc.get('name'), sc.get('role')
    if name:
        fn, fr = F('Inter-Bold.otf', 42), F('Inter-SemiBold.otf', 32)
        x0, y0 = 80 + (1 - a) * -80, 1190
        wbox = max(d.textlength(name, font=fn), d.textlength(role or '', font=fr)) + 64
        d.rounded_rectangle([x0, y0, x0 + wbox, y0 + 120], 20, fill=NAVY + (int(230 * a),))
        d.rectangle([x0, y0 + 16, x0 + 8, y0 + 104], fill=CYAN + (int(255 * a),))
        d.text((x0 + 32, y0 + 14), name, font=fn, fill=WHITE + (int(255 * a),))
        if role: d.text((x0 + 32, y0 + 68), role, font=fr, fill=MUTED + (int(255 * a),))

# ------------------------------------------------------------------ main
def main(src, out):
    spec = json.load(open(src))
    brand = spec.get('brand', {'name': 'Rushkar Technology', 'url': 'rushkar.com'})
    scenes = spec['scenes']
    base = os.path.dirname(os.path.abspath(src))
    clips = tts(scenes, spec.get('voice', 'am_michael'), float(spec.get('speed', 1.07)), base)
    readers = {}
    gap = int(SR * 0.18)
    timeline, voice = [], []
    t = 0.35
    voice.append(np.zeros(int(SR * 0.35), np.float32))
    for sc, cl in zip(scenes, clips):
        dur = len(cl) / SR
        timeline.append((sc, t, dur, word_times(sc['say'], dur)))
        voice += [cl, np.zeros(gap, np.float32)]; t += dur + gap / SR
    end_card = spec.get('end_card', True)   # false for Instagram loop cuts: no 'Follow' card, the video loops into the hook
    end_dur = 2.2 if end_card else 0.25
    total = t + end_dur
    voice.append(np.zeros(int(SR * end_dur), np.float32))
    v = np.concatenate(voice)
    v = v / (np.max(np.abs(v)) + 1e-6) * 0.92
    mix = v + music_bed(len(v))
    mix = np.clip(mix, -1, 1)
    wav = out.replace('.mp4', '.wav')
    with wave.open(wav, 'wb') as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((mix * 32767).astype(np.int16).tobytes())

    bg = make_bg()
    nframes = int(total * FPS)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
           '-shortest', '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    glow = None
    for fi in range(nframes):
        tt = fi / FPS
        if fi % 3 == 0: glow = glow_layer(tt)
        cur = None
        for item in timeline:
            if item[1] - 0.12 <= tt < item[1] + item[2] + 0.18: cur = item
        if cur is None and tt < timeline[0][1]: cur = timeline[0]
        pres = cur is not None and tt < t and cur[0].get('video')
        if pres:
            key = id(cur[0])
            if key not in readers:
                vp = cur[0]['video']; readers[key] = ClipFrames(vp if os.path.isabs(vp) else os.path.join(base, vp))
            pf = readers[key].next() if tt >= cur[1] else None
            if pf is None:
                pf = readers[key].last or readers[key].next()
            frame = pf.convert('RGBA')
        else:
            frame = Image.blend(bg, glow, 0.28).convert('RGBA')
        layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        if tt >= t:
            if end_card: draw_end(d, tt - t, brand)
        elif cur:
            sc, st, dur, words = cur
            if pres:
                # dark band at the top so the brand header stays readable over bright office backgrounds
                for yy in range(0, 220, 4):
                    d.rectangle([0, yy, W, yy + 4], fill=(0, 0, 0, int(150 * (1 - yy / 220))))
                draw_presenter(layer, d, sc, tt - st)
            else:
                draw_scene(layer, d, sc, tt - st, dur)
            draw_captions(d, words, tt - st)
        draw_brand(d, tt, total, brand)
        frame.alpha_composite(layer)
        p.stdin.write(frame.convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    for r in readers.values(): r.p.kill()
    os.remove(wav)
    print(json.dumps({'out': out, 'seconds': round(total, 2), 'mb': round(os.path.getsize(out) / 1e6, 2)}))

if __name__ == '__main__':
    if len(sys.argv) < 3: print(__doc__); sys.exit(1)
    main(sys.argv[1], sys.argv[2])
