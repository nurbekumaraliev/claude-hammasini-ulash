#!/usr/bin/env python3
"""Sotuv videosi yig'uvchi (telefon versiyasi uchun, ElevenLabs sandbox'da ishlaydi).

Kirish papkasi (birinchi argument, odatda /workspace/in):
  - rasmlar: ovoz va .json bo'lmagan hamma fayl, nom tartibida (JPG, PNG, WebP,
    iPhone HEIC; kengaytma muhim emas — ichiga qarab aniqlanadi, EXIF bo'yicha tik qilinadi)
  - ovoz: birinchi *.mp3 / *.wav / *.m4a fayli
  - matn.json: {"biznes": "...", "ilgak": "...", "narx": "...", "aloqa": "...",
                "matn": "to'liq ssenariy (so'zlar vaqti bo'lmasa kerak)"}
  - sozlar.json (ixtiyoriy): [{"text": "so'z", "start": 0.12, "end": 0.40}, ...]
Chiqish: ikkinchi argument papkasiga sotuv.mp4 (1080x1920, 30 fps, H.264 + AAC).
Faqat ffmpeg, ffprobe va python3 kerak. Internet kerak emas.
"""
import json
import os
import shutil
import subprocess
import sys

W, H, FPS = 1080, 1920, 30
FADE = 0.3
AUDIO_EXT = (".mp3", ".wav", ".m4a", ".aac", ".ogg")
SKIP_EXT = (".json", ".py", ".txt", ".ass", ".mp4", ".mov", ".srt")
HEIF_BRANDS = (b"heic", b"heix", b"hevc", b"hevx", b"heim", b"heis", b"mif1", b"msf1", b"avif")


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if p.returncode != 0:
        sys.stderr.write(p.stderr[-3000:])
        raise SystemExit("ffmpeg xato berdi: " + " ".join(cmd[:3]))
    return p.stdout


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1:nk=1", path])
    return float(out.strip())


def quiet(cmd):
    return subprocess.run(cmd, capture_output=True, stdin=subprocess.DEVNULL).returncode == 0


def probe_size(path):
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "stream=width,height", "-of", "csv=p=0", path],
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    try:
        w, h = [int(v) for v in p.stdout.strip().splitlines()[0].split(",")[:2]]
        return (w, h) if w > 1 and h > 1 else None
    except (IndexError, ValueError):
        return None


def is_heif(path):
    try:
        with open(path, "rb") as f:
            head = f.read(12)
    except OSError:
        return False
    return head[4:8] == b"ftyp" and head[8:12] in HEIF_BRANDS


def prepare_image(path, tmp, idx):
    """Telefon rasmini tayyorlaydi: HEIC -> JPEG, EXIF bo'yicha tik qiladi, juda kattasini kichraytiradi.
    (yo'l, eni, bo'yi) qaytaradi; o'qib bo'lmasa None."""
    out = os.path.join(tmp, f"rasm_{idx:02d}.jpg")
    done = False
    if is_heif(path):
        if shutil.which("vips"):
            done = quiet(["vips", "autorot", path, out]) or quiet(["vips", "copy", path, out])
        if not done:
            done = quiet(["ffmpeg", "-y", "-v", "error", "-i", path, "-frames:v", "1", out])
        if not done:
            return None
    else:
        try:
            from PIL import Image, ImageOps
            with Image.open(path) as im:
                im = ImageOps.exif_transpose(im)
                im.thumbnail((3000, 3000))
                im.convert("RGB").save(out, "JPEG", quality=92)
            done = True
        except Exception:
            done = bool(shutil.which("vips")) and quiet(["vips", "autorot", path, out])
    use = out if done and os.path.exists(out) else path
    size = probe_size(use)
    if not size and use != path:
        use, size = path, probe_size(path)
    return (use, size[0], size[1]) if size else None


def find_font():
    cands = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
    ]
    for c in cands:
        if os.path.exists(c):
            return c
    if shutil.which("fc-list"):
        out = subprocess.run(["fc-list", ":style=Bold", "file"],
                             capture_output=True, text=True).stdout
        for line in out.splitlines():
            f = line.split(":")[0].strip()
            if f.lower().endswith((".ttf", ".otf")):
                return f
    return None


def font_name(path):
    if not path:
        return "Sans"
    base = os.path.basename(path).lower()
    if base.startswith("dejavusans"):
        return "DejaVu Sans"
    if base.startswith("arial"):
        return "Arial"
    if shutil.which("fc-scan"):
        out = subprocess.run(["fc-scan", "--format", "%{family[0]}", path],
                             capture_output=True, text=True).stdout.strip()
        if out:
            return out
    return "Sans"


def ass_time(t):
    t = max(0.0, t)
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def esc(text):
    return (text or "").replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", " ")


def even_words(text, total):
    words = [w for w in (text or "").split() if w]
    if not words:
        return []
    weights = [len(w) + 2 for w in words]
    scale = (total - 0.2) / sum(weights)
    t, res = 0.1, []
    for w, k in zip(words, weights):
        d = k * scale
        res.append({"text": w, "start": t, "end": t + d})
        t += d
    return res


def build_ass(path, fontname, words, info, total):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,{fontname},70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,6,2,2,60,60,430,1
Style: Title,{fontname},96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,8,70,70,260,1
Style: Price,{fontname},88,&H00000000,&H00000000,&H0000D7FF,&H0000D7FF,-1,0,0,0,100,100,0,0,3,24,0,5,70,70,0,1
Style: End,{fontname},100,&H00FFFFFF,&H00FFFFFF,&H00000000,&HB4000000,-1,0,0,0,100,100,0,0,3,40,0,5,70,70,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    end_start = max(0.0, total - 3.0)
    # Sarlavhalar: ilgak (boshida), narx (o'rtada), oxirgi 3 s — biznes + aloqa.
    if info.get("ilgak"):
        ev.append((0.0, min(3.2, end_start), "Title",
                   r"{\fad(250,200)\move(540,330,540,260,0,350)\t(0,350,\fscx105\fscy105)}" + esc(info["ilgak"])))
    if info.get("narx"):
        a = min(max(total * 0.62, 3.5), max(end_start - 3.5, 3.5))
        ev.append((a, min(a + 4.0, end_start), "Price",
                   r"{\fad(200,200)\pos(540,700)\fscx70\fscy70\t(0,300,\fscx100\fscy100)}" + esc(info["narx"])))
    end_text = esc(info.get("biznes", "")).upper()
    if info.get("aloqa"):
        end_text += r"\N" + esc(info["aloqa"])
    if end_text.strip():
        ev.append((end_start, total, "End", r"{\fad(300,0)\pos(540,960)}" + end_text))
    # So'zma-so'z subtitr: 3 tadan so'z, hozirgisi sariq.
    words = [w for w in words if w.get("text", "").strip() and w["start"] < end_start]
    groups = [words[i:i + 3] for i in range(0, len(words), 3)]
    for g in groups:
        for j, w in enumerate(g):
            s = w["start"]
            e = g[j + 1]["start"] if j + 1 < len(g) else w["end"]
            e = min(max(e, s + 0.05), end_start)
            parts = []
            for k, x in enumerate(g):
                t = esc(x["text"].strip())
                parts.append(r"{\c&H0000FFFF&}" + t + r"{\c&H00FFFFFF&}" if k == j else t)
            ev.append((s, e, "Sub", " ".join(parts)))
    lines = [f"Dialogue: 0,{ass_time(a)},{ass_time(b)},{st},,0,0,0,,{tx}" for a, b, st, tx in ev if b > a]
    with open(path, "w", encoding="utf-8") as f:
        f.write(head + "\n".join(lines) + "\n")


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "/workspace/in"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("OUT", ".")
    tmp = os.environ.get("TMP") or os.path.join(out_dir, "_tmp")
    os.makedirs(tmp, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)

    files = sorted(set(os.path.join(src, f) for f in os.listdir(src)))
    auds = [p for p in files if p.lower().endswith(AUDIO_EXT)]
    if not auds:
        raise SystemExit("Ovoz fayli topilmadi")
    audio = auds[0]
    imgs, skipped = [], []
    for p in files:
        if os.path.isdir(p) or p.lower().endswith(AUDIO_EXT + SKIP_EXT):
            continue
        ready = prepare_image(p, tmp, len(imgs))
        if ready:
            imgs.append(ready)
        else:
            skipped.append(os.path.basename(p))
            sys.stderr.write("Rasm o'qilmadi, o'tkazib yuborildi: " + os.path.basename(p) + "\n")
    info = {}
    if os.path.exists(os.path.join(src, "matn.json")):
        info = json.load(open(os.path.join(src, "matn.json"), encoding="utf-8"))
    total = duration(audio) + 0.3

    words = []
    wpath = os.path.join(src, "sozlar.json")
    if os.path.exists(wpath):
        raw = json.load(open(wpath, encoding="utf-8"))
        if isinstance(raw, dict):
            raw = raw.get("words", [])
        words = [{"text": str(w.get("text", w.get("word", ""))),
                  "start": float(w.get("start", 0)), "end": float(w.get("end", 0))}
                 for w in raw if str(w.get("type", "word")) == "word"]
    if not words:
        words = even_words(info.get("matn", ""), total - 3.0)

    # 1) Kadrlar: har biri ~2 s, sekin zoom, xira fon. Rasm bo'lmasa — rangli fon.
    n = max(1, round((total + FADE) / 2.1))
    clip_len = (total + (n - 1) * FADE) / n
    frames = int(clip_len * FPS) + 2
    clips = []
    for i in range(n):
        c = os.path.join(tmp, f"k{i:02d}.mp4")
        if imgs:
            img, iw, ih = imgs[i % len(imgs)]
            k = min(W / iw, H / ih)
            fw, fh = int(iw * k) // 2 * 2, int(ih * k) // 2 * 2
            z =["min(1+0.0012*on,1.18)", "max(1.18-0.0012*on,1)"][i % 2]
            x = ["iw/2-(iw/zoom/2)", "(iw-iw/zoom)*on/%d" % frames, "(iw-iw/zoom)*(1-on/%d)" % frames][i % 3]
            fc = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:5,eq=brightness=-0.12[bg];"
                  f"[0:v]scale={fw*2}:{fh*2},setsar=1,zoompan=z='{z}':x='{x}':y='ih/2-(ih/zoom/2)':d={frames}:s={fw}x{fh}:fps={FPS}[fg];"
                  f"[bg]loop=-1:1,trim=0:{clip_len:.3f}[bgl];"
                  f"[bgl][fg]overlay=(W-w)/2:(H-h)/2:shortest=1,setsar=1,format=yuv420p[v]")
            run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-t", f"{clip_len:.3f}", "-i", img,
                 "-filter_complex", fc, "-map", "[v]", "-t", f"{clip_len:.3f}", "-r", str(FPS),
                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", c])
        else:
            colors = ["0x1E3A8A", "0x9D174D", "0x065F46", "0x7C2D12"]
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                 "-i", f"color=c={colors[i % 4]}:s={W}x{H}:r={FPS}:d={clip_len:.3f}",
                 "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", c])
        clips.append(c)

    # 2) Kadrlarni xfade bilan ulash.
    base = os.path.join(tmp, "kadrlar.mp4")
    if len(clips) == 1:
        shutil.copy(clips[0], base)
    else:
        args, parts, prev, off = [], [], "[0:v]", 0.0
        for c in clips:
            args += ["-i", c]
        for i in range(1, len(clips)):
            off += clip_len - FADE
            lab = f"[x{i}]"
            parts.append(f"{prev}[{i}:v]xfade=transition=fade:duration={FADE}:offset={off:.3f}{lab}")
            prev = lab
        run(["ffmpeg", "-y", "-v", "error"] + args +
            ["-filter_complex", ";".join(parts), "-map", prev, "-c:v", "libx264",
             "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", base])

    # 3) Matn + subtitr + ovoz.
    font = find_font()
    ass = os.path.join(tmp, "matn.ass")
    build_ass(ass, font_name(font), words, info, total)
    fontsdir = os.path.dirname(font) if font else ""
    ass_arg = ass.replace("\\", "/").replace(":", r"\:")
    vf = f"subtitles='{ass_arg}'"
    if fontsdir:
        vf += ":fontsdir='" + fontsdir.replace("\\", "/").replace(":", r"\:") + "'"
    final = os.path.join(out_dir, "sotuv.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-i", base, "-i", audio, "-vf", vf,
         "-map", "0:v", "-map", "1:a", "-t", f"{total:.3f}", "-r", str(FPS),
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", final])
    print(json.dumps({"fayl": final, "soniya": round(duration(final), 2),
                      "kadr": len(clips), "rasm": len(imgs), "oqilmadi": skipped,
                      "shrift": font}, ensure_ascii=False))


if __name__ == "__main__":
    main()
