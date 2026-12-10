#!/usr/bin/env python3
"""Render the 1.7 8-bit sound effects for BroDetective (data/audio/sfx/*.wav).

All sounds are synthesised here from pulse/square waves, so they are original
and use no samples. Only the Python standard library is needed.
Copyright (c) 2026 Tux Bros — MIT
"""
import math
import os
import struct
import sys
import wave

RATE = 22050
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "data", "audio", "sfx")


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12.0)


def pulse(freq, t, duty=0.5):
    phase = (freq * t) % 1.0
    return 1.0 if phase < duty else -1.0


def note(buf, start, dur, pitch, amp, duty=0.5, attack=0.004, decay=None,
         vibrato=0.0, slide=0.0):
    """Add one pulse-wave note with a short attack and an exponential decay."""
    n0 = int(start * RATE)
    n1 = min(len(buf), int((start + dur) * RATE))
    decay = decay if decay is not None else dur * 0.6
    f0 = midi(pitch)
    for i in range(n0, n1):
        t = (i - n0) / RATE
        f = f0 * (2 ** (slide * t / 12.0))
        if vibrato:
            f *= 1 + 0.012 * math.sin(2 * math.pi * vibrato * t)
        env = min(1.0, t / attack) * math.exp(-t / decay)
        # short release so the note never ends with a click
        left = (n1 - i) / RATE
        if left < 0.01:
            env *= left / 0.01
        buf[i] += amp * env * pulse(f, t, duty)


def render(length, notes):
    buf = [0.0] * int(length * RATE)
    for kw in notes:
        note(buf, **kw)
    return buf


def save(name, buf, peak=0.22):
    top = max(abs(x) for x in buf) or 1.0
    data = b"".join(struct.pack("<h", int(max(-1, min(1, x / top * peak)) * 32767))
                    for x in buf)
    path = os.path.join(OUT, name)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(data)
    return path


def main():
    os.makedirs(OUT, exist_ok=True)
    sounds = {}
    # coin: two bright notes a fifth apart (D6 -> A6), 12.5 % pulse
    sounds["coin.wav"] = render(0.45, [
        dict(start=0.00, dur=0.07, pitch=86, amp=0.8, duty=0.125, decay=0.08),
        dict(start=0.07, dur=0.34, pitch=93, amp=0.8, duty=0.125, decay=0.14),
    ])
    # right: a cheerful rising blip, G5 -> C6 -> E6, 25 % pulse
    sounds["right.wav"] = render(0.32, [
        dict(start=0.00, dur=0.06, pitch=79, amp=0.7, duty=0.25, decay=0.06),
        dict(start=0.06, dur=0.06, pitch=84, amp=0.7, duty=0.25, decay=0.06),
        dict(start=0.12, dur=0.18, pitch=88, amp=0.8, duty=0.25, decay=0.09),
    ])
    # wrong: soft low buzz, F3 sliding down to D3, square with gentle vibrato
    sounds["wrong.wav"] = render(0.38, [
        dict(start=0.00, dur=0.36, pitch=53, amp=0.6, duty=0.5, attack=0.015,
             decay=0.25, vibrato=7, slide=-3),
    ])
    # win: short original jingle C5 E5 G5, then C6 with a G5 under-note
    sounds["win.wav"] = render(0.95, [
        dict(start=0.00, dur=0.11, pitch=72, amp=0.7, duty=0.25, decay=0.10),
        dict(start=0.11, dur=0.11, pitch=76, amp=0.7, duty=0.25, decay=0.10),
        dict(start=0.22, dur=0.11, pitch=79, amp=0.7, duty=0.25, decay=0.10),
        dict(start=0.33, dur=0.60, pitch=84, amp=0.8, duty=0.125, decay=0.30),
        dict(start=0.33, dur=0.60, pitch=79, amp=0.35, duty=0.5, decay=0.30),
        dict(start=0.33, dur=0.60, pitch=60, amp=0.35, duty=0.5, decay=0.30),
    ])
    # click: a tiny tick (not hooked up yet)
    sounds["click.wav"] = render(0.04, [
        dict(start=0.00, dur=0.03, pitch=96, amp=0.5, duty=0.125, attack=0.001, decay=0.008),
    ])
    peaks = {"coin.wav": 0.22, "right.wav": 0.20, "wrong.wav": 0.16,
             "win.wav": 0.22, "click.wav": 0.10}
    for name, buf in sounds.items():
        print(save(name, buf, peaks[name]))


if __name__ == "__main__":
    sys.exit(main())
