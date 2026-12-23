<div align="center">

<img src="data/brodetective.svg" alt="BroDetective icon" width="96" height="96">

<h1>BroDetective</h1>

<p><strong>Cozy picture-story detective cases for learning German.</strong><br>
Solve small mysteries in real German (A2–B1), earn coins, and unlock new stories — fully offline.</p>

<p>
<img src="https://img.shields.io/badge/Debian%20%2F%20Xfce-0f766e?style=flat-square&logo=debian&logoColor=white" alt="Debian / Xfce">
<img src="https://img.shields.io/badge/Python%203%20%C2%B7%20GTK%203-6d28d9?style=flat-square&logo=python&logoColor=white" alt="Python 3 · GTK 3">
<a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square" alt="License: MIT"></a>
<img src="https://img.shields.io/badge/by-Tux%20Bros-334155?style=flat-square" alt="Tux Bros">
</p>

<img src="screenshots/menu.png" alt="BroDetective main menu" width="720"><br>
<b>Main menu</b> · story tiles, coins and your little home

</div>

## Highlights

- **Five detective stories** — from the free pilot *Die verschwundene Tasche* to *Der kopflose Reiter*, the winter case *Die Spur im Schnee*, *Der Palatschinken-Dieb* and the voice episode *Die Stimme am Telefon*; unlock each with coins you earn.
- **Picture cards** — hand-drawn storybook scenes with German on one side and English on the other, plus key words (English and Slovak) and a short grammar spotlight.
- **Mini games** — order a dialogue, fill in the missing word, build sentences and unscramble words; `ae`/`oe`/`ue`/`ss` count for umlauts and ß.
- **Listening games** — the voice episode adds narrated scenes, a voicemail, click-what-you-hear, dictation and optional offline speaking practice.
- **Wörterbuch & Mein Zuhause** — every key word you meet is collected, and coins decorate your own small home; a daily streak keeps you coming back.
- **Umlaut bar & hints** — one-click ä ö ü ß, and hints that cost a few coins.

## Quick start

Download `brodetective_1.8.1_all.deb` from [Releases](https://github.com/tuxbros/brodetective/releases/latest), then:

```bash
sudo apt install ./brodetective_1.8.1_all.deb
```

<details>
<summary><b>Requirements</b></summary>

- `python3`, `python3-gi`, `gir1.2-gtk-3.0`
- For sound (recommended): `gir1.2-gstreamer-1.0`, `gir1.2-gst-plugins-base-1.0` `gstreamer1.0-plugins-base`, `gstreamer1.0-plugins-good` and `gstreamer1.0-pulseaudio` (or `gstreamer1.0-pipewire`)
- Optional extras (spelling hints, speaking practice): see the notes in [CHANGELOG.md](CHANGELOG.md) and [CREDITS.md](CREDITS.md)
</details>

<details>
<summary><b>Run from source</b></summary>

```bash
./run                 # play from the source tree
./install.sh          # install into ~/.local (./install.sh uninstall to remove)
brodetective --reset  # start again with a fresh save
```

See [CHANGELOG.md](CHANGELOG.md) for what changed in each release.
</details>

---

<div align="center">
<sub>Code: MIT License · Stories, art and sounds: <a href="LICENSE-CONTENT.md">CC BY-NC-SA 4.0</a> · Voices: see <a href="CREDITS.md">CREDITS.md</a><br>
© 2026 Tux Bros</sub>
</div>
