# BroDetective credits

Made by **Tux Bros**.

## Licences

- Code: MIT licence (see [LICENSE](LICENSE)).
- Stories, characters, pictures and sounds: CC BY-NC-SA 4.0, © 2026 Tux Bros
  (https://creativecommons.org/licenses/by-nc-sa/4.0/, see [LICENSE-CONTENT.md](LICENSE-CONTENT.md)).

## Voices (EPISODE 4 „Die Stimme am Telefon“)

All speech was rendered once, offline, with **Piper** text-to-speech
(https://github.com/rhasspy/piper, MIT) and ships as small Ogg Vorbis files.
The game itself needs no text-to-speech.

| Voice model | Used for | Licence |
|---|---|---|
| de_DE-kerstin-medium | Lena (narrator), Karin (pitched lower, a bit faster) | CC0 (public domain) |
| de_DE-thorsten-high | Jonas, the gym announcement (speaker effect) | CC0 (public domain), voice: Thorsten Müller |
| de_DE-thorsten_emotional-medium (speaker "neutral") | the sausage-stand vendor (pitched lower) | CC0 (public domain), voice: Thorsten Müller |

Model cards: https://huggingface.co/rhasspy/piper-voices (de/de_DE/…/MODEL_CARD).

## Sounds

Every sound effect (church bells, tram ding-ding, barbell drop, voicemail
beeps, room tone) was synthesised for this game with numpy and SoX in
`tools/make_audio4.py`. No recordings from other people are used.
The market crowd under Lena's intro is made from the CC0 voices above.
Our sounds: CC BY-NC-SA 4.0, © 2026 Tux Bros. The Piper voice models in them stay CC0.
The 1.7 8-bit sound effects (coin, right, wrong, win, click) were synthesised
for this game with the Python standard library in `tools/make_sfx.py`.

## Art

Story pictures were made for BroDetective by the Tux Bros.
