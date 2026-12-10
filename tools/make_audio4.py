#!/usr/bin/env python3
"""Build-time only: renders all audio of episode 4 "Die Stimme am Telefon".

Speech: Piper (offline neural TTS) with the CC0 voices Kerstin (Lena, Karin)
and Thorsten (Jonas, the vendor, the gym announcement). German text is read
from the TTS script in drafts/ep4-stimme-am-telefon.md.
Sound effects are synthesised here with numpy (no recordings), CC0.
Writes data/audio/ep4/*.ogg. tux-pc needs none of this: it only plays the .ogg.

Run:  PIPER_VENV=/path/to/venv PIPER_VOICES=/path/to/voices <venv>/bin/python tools/make_audio4.py
Needs: piper-tts and numpy in that venv, sox and ffmpeg (libvorbis) on PATH.
Copyright (c) 2026 Tux Bros — MIT
"""
import os
import re
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "drafts" / "ep4-stimme-am-telefon.md"
OUT = ROOT / "data" / "audio" / "ep4"
VENV = Path(os.environ.get("PIPER_VENV", "/workspace/tuxbros/bd-voice/venv"))
VOICES = Path(os.environ.get("PIPER_VOICES", "/workspace/tuxbros/bd-voice/voices"))
SR = 22050
TMP = Path(tempfile.mkdtemp(prefix="bd-audio-"))
rng = np.random.default_rng(4)

# who speaks with which Piper voice; pitch in cents (sox), length > 1 = slower
CAST = {
    "LENA":   dict(model="de_DE-kerstin-medium", length=1.0, pitch=0),
    "KARIN":  dict(model="de_DE-kerstin-medium", length=0.95, pitch=-250),
    "JONAS":  dict(model="de_DE-thorsten-high", length=1.0, pitch=0),
    "VENDOR": dict(model="de_DE-thorsten_emotional-medium", speaker=4, length=0.95, pitch=-200),
    "PA":     dict(model="de_DE-thorsten-high", length=1.08, pitch=-100),
}
# pronunciation fixes, only for the speech engine (the text in the app is unchanged)
SAY = [(r"\bBim\b", "[[bˈɪm]]"), (r"\bPalatschinken\b", "[[palatʃˈɪŋkən]]")]


# --------------------------------------------------------------- helpers ---
def read_wav(path):
    with wave.open(str(path)) as w:
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
    return data.astype(np.float32) / 32768.0


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def sox(x, *effects):
    a, b = TMP / "sa.wav", TMP / "sb.wav"
    write_wav(a, x * 0.5)   # headroom for filters and reverb
    subprocess.run(["sox", "-V1", str(a), str(b)] + [str(e) for e in effects], check=True)
    return read_wav(b)


def speak(who, text, slow=1.0):
    c = CAST[who]
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    raw = TMP / "tts.wav"
    cmd = [str(VENV / "bin" / "piper"), "-m", str(VOICES / (c["model"] + ".onnx")),
           "--length-scale", str(c["length"] * slow), "-f", str(raw)]
    if "speaker" in c:
        cmd += ["-s", str(c["speaker"])]
    subprocess.run(cmd, input=text.encode(), check=True, stderr=subprocess.DEVNULL)
    out = TMP / "tts22.wav"
    eff = ["rate", str(SR)]
    if c["pitch"]:
        eff = ["pitch", str(c["pitch"])] + eff
    subprocess.run(["sox", "-V1", "-G", str(raw), "-c", "1", str(out)] + eff, check=True)
    return norm(read_wav(out), 0.9)


def norm(x, peak=0.9):
    m = np.max(np.abs(x)) or 1.0
    return x * (peak / m)


def silence(sec):
    return np.zeros(int(SR * sec), dtype=np.float32)


def cat(*parts):
    return np.concatenate([p.astype(np.float32) for p in parts])


def overlay(base, x, at, gain=1.0):
    i = int(at * SR)
    end = i + len(x)
    if end > len(base):
        base = cat(base, silence((end - len(base)) / SR + 0.01))
    base[i:i + len(x)] += x * gain
    return base


def t(sec):
    return np.arange(int(SR * sec)) / SR


# ------------------------------------------------------ synthesised sounds ---
def church_bell(f=196.0, dur=3.2):
    tt = t(dur)
    parts = [(0.5, 0.6, 0.6), (1.0, 1.0, 1.1), (1.19, 0.55, 1.6), (1.5, 0.4, 1.9),
             (2.0, 0.5, 2.2), (2.51, 0.25, 3.0), (3.0, 0.2, 3.6), (4.07, 0.12, 4.5)]
    x = sum(a * np.sin(2 * np.pi * f * r * tt + rng.random()) * np.exp(-k * tt) for r, a, k in parts)
    strike = rng.standard_normal(len(tt)) * np.exp(-tt * 60) * 0.3
    return norm(x + strike, 0.8)


def bells(n=6, gap=1.5):
    out = silence(gap * (n - 1) + 3.3)
    for i in range(n):
        out = overlay(out, church_bell(), i * gap)
    return norm(sox(norm(out), "reverb", 35, "lowpass", 4500), 0.85)


def tram_ding(f=1250.0):
    tt = t(0.9)
    x = (np.sin(2 * np.pi * f * tt) + 0.45 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 3)
         + 0.2 * np.sin(2 * np.pi * f * 5.4 * tt) * np.exp(-tt * 6)) * np.exp(-tt * 4.5)
    return norm(x, 0.8)


def ding_ding():
    out = silence(1.5)
    out = overlay(out, tram_ding(), 0.0)
    out = overlay(out, tram_ding(), 0.32)
    rumble = sox(rng.standard_normal(int(SR * 1.5)).astype(np.float32) * 0.15, "lowpass", 180)
    return norm(out + rumble, 0.85)


def barbell_drop():
    tt = t(1.4)
    thump = np.sin(2 * np.pi * (45 + 60 * np.exp(-tt * 25)) * tt) * np.exp(-tt * 7)
    noise = sox(rng.standard_normal(len(tt)).astype(np.float32), "lowpass", 900) * np.exp(-tt * 18)
    clang = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * k)
                for f, a, k in [(523, 0.25, 9), (1187, 0.18, 12), (1931, 0.12, 15), (2770, 0.08, 20)])
    x = thump + 0.8 * noise + clang
    bounce = np.roll(x * 0.25, int(0.28 * SR))
    bounce[: int(0.28 * SR)] = 0
    return norm(x + bounce, 0.95)


def beep(sec=0.35, f=1000.0):
    tt = t(sec)
    env = np.minimum(1, np.minimum(tt / 0.01, (sec - tt) / 0.01))
    return 0.5 * np.sin(2 * np.pi * f * tt) * env


def room_tone(sec, level=0.012):
    return sox(rng.standard_normal(int(SR * sec)).astype(np.float32), "lowpass", 1200) * level * 8


def crowd(sec):
    """Market babble made from the CC0 voices themselves, far away and blurred."""
    phrases = [("LENA", "Guten Morgen! Zwei Semmeln, bitte."), ("JONAS", "Was kostet das?"),
               ("LENA", "Danke schön, einen schönen Tag noch."), ("JONAS", "Ja, gerne, und noch ein Kilo Äpfel."),
               ("KARIN", "Schau mal, die Tomaten sind heute billig."), ("VENDOR", "Frische Brezen, frisch vom Ofen!")]
    out = silence(sec)
    for i in range(14):
        who, text = phrases[i % len(phrases)]
        v = speak(who, text)
        out = overlay(out, v, rng.uniform(0, max(0.1, sec - len(v) / SR)), 0.35)
    out = out[: int(SR * sec)]
    return norm(sox(norm(out), "lowpass", 1800, "reverb", 60), 0.25)


def phone(x):
    return norm(sox(x, "highpass", 320, "lowpass", 3300, "compand", "0.02,0.2", "-60,-60,-30,-15,0,-8"), 0.85)


def distant(x):
    return norm(sox(x, "lowpass", 3400, "reverb", 20, 50, 40), 0.8)


def pa_speaker(x):
    return norm(sox(x, "highpass", 450, "lowpass", 3800, "overdrive", 6, "reverb", 45), 0.75)


def slower(x):
    """Slow replay for dictation: slower voice plus time-stretch, same pitch."""
    return norm(sox(x, "tempo", "-s", "0.8"), 0.9)


def fade(x, inn=0.05, out=0.3):
    n = len(x)
    env = np.ones(n, dtype=np.float32)
    a, b = int(inn * SR), int(out * SR)
    if a:
        env[:a] = np.linspace(0, 1, a)
    if b:
        env[-b:] = np.linspace(1, 0, b)
    return x * env


# ---------------------------------------------------- TTS script ---
def tts_script():
    text = DRAFT.read_text(encoding="utf-8").split("## TTS script", 1)[1].split("## Games", 1)[0]
    scenes = {}
    parts = re.split(r"(?m)^### Szene (\d+)\s*$", text)
    for i in range(1, len(parts), 2):
        lines = [ln.strip() for ln in parts[i + 1].strip().splitlines() if ln.strip() and ln.strip() != "---"]
        scenes[int(parts[i])] = lines
    return scenes


def line_text(ln):
    """'[cue] VENDOR: text' -> ('VENDOR', 'text'); '[cue]' -> (None, cue)."""
    ln = re.sub(r"^\[[^\]]*\]\s*", "", ln) if re.match(r"^\[[^\]]*\]\s*[A-Z]+:", ln) else ln
    m = re.match(r"^([A-Z]+):\s*(.*)$", ln)
    if m:
        return m.group(1), m.group(2)
    return None, ln


def encode(name, x):
    OUT.mkdir(parents=True, exist_ok=True)
    w = TMP / (name + ".wav")
    write_wav(w, x)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(w), "-ac", "1", "-c:a", "libvorbis",
                    "-q:a", "2", str(OUT / (name + ".ogg"))], check=True)
    keep = os.environ.get("KEEP_WAV")
    if keep:
        Path(keep).mkdir(parents=True, exist_ok=True)
        write_wav(Path(keep) / (name + ".wav"), x)
    print("wrote", name + ".ogg", "%.1f s" % (len(x) / SR))


def main():
    sc = tts_script()
    # --- scene 1: Lena's intro over a quiet market ---------------------------
    parts = []
    for ln in sc[1]:
        who, text = line_text(ln)
        if who == "LENA":
            parts += [speak("LENA", text), silence(0.45)]
        else:
            parts += [silence(0.6)]          # "[market crowd, quiet]": a short breath, crowd runs under
    voice = cat(silence(0.8), *parts, silence(0.6))
    bed = crowd(len(voice) / SR)
    encode("s1-lena", fade(voice + 0.6 * bed[: len(voice)], 0.4, 0.8))

    # --- scene 2: the voicemail, layers one after another --------------------
    k_lines = [line_text(ln)[1] for ln in sc[2] if ln.startswith("KARIN:")]
    v_lines = [line_text(ln)[1] for ln in sc[2] if "VENDOR:" in ln]
    pa_line = [line_text(ln)[1] for ln in sc[2] if "PA:" in ln][0]
    karin = cat(*[cat(phone(speak("KARIN", k)), silence(0.35)) for k in k_lines])
    lay_bells = phone(bells()) * 0.75
    lay_tram = phone(ding_ding()) * 0.7
    lay_vendor = [phone(distant(speak("VENDOR", v))) * 0.7 for v in v_lines]
    lay_bamm = phone(barbell_drop()) * 0.8
    lay_pa = phone(pa_speaker(speak("PA", pa_line))) * 0.6
    gym = cat(lay_bamm, silence(0.4), lay_pa)
    seq = [beep(), silence(0.4), karin, silence(0.5), lay_bells, silence(0.4), lay_tram,
           silence(0.5), lay_vendor[0], silence(0.6), lay_vendor[1], silence(0.6), gym,
           silence(0.5), beep(0.5, 800)]
    vm = cat(*seq)
    vm = vm + phone(room_tone(len(vm) / SR + 0.1))[: len(vm)] * 0.12
    encode("voicemail", fade(vm, 0.02, 0.1))
    # each layer on its own, for the listening game (still through the phone)
    encode("vm-bells", lay_bells)
    encode("vm-tram", lay_tram)
    encode("vm-vendor1", lay_vendor[0])
    encode("vm-vendor2", lay_vendor[1])
    encode("vm-gym", gym)
    encode("vm-pa", lay_pa)

    # --- dictation and the speaking line, clean voices -----------------------
    dict1 = "Ich liege zu Hause im Bett."
    dict2 = "Die Glocken schlagen sechs Mal."
    encode("dict1", speak("KARIN", dict1))
    encode("dict1-slow", slower(speak("KARIN", dict1, slow=1.3)))
    encode("dict2", speak("JONAS", dict2))
    encode("dict2-slow", slower(speak("JONAS", dict2, slow=1.3)))
    for i, line in enumerate(["Hör mal! Das ist die Bim.", "Die Glocken schlagen sechs Mal.",
                              "Karin war nicht zu Hause."]):
        encode("speak%d" % (i + 1), speak("JONAS", line))


if __name__ == "__main__":
    main()
