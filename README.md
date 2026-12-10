# BroDetective

A small, offline detective story game for learning German (Deutsch), from A2 to B1.
Part of the Bro Collection by Tux Bros.

![Game screenshot](art/1.2/winter5.jpg)

Follow Jonas, a young detective who trains at the gym, through picture stories
written in real German:

- **Die verschwundene Tasche** (The Missing Bag): the pilot.
  It is free and always unlocked. Max's gym bag goes missing and Jonas takes his first case.
- **Der kopflose Reiter** (The Headless Rider): Jonas and his friend Lena from the
  bakery find out who is behind the headless rider that scares their old town at
  night. You unlock it with coins earned in the pilot.
- **Die Spur im Schnee** (The Trail in the Snow): the winter story. Lena's cash box
  disappears from the Christkindlmarkt overnight, and there is only one set of
  footprints in the fresh snow. You unlock it with 125 coins.
- **Der Palatschinken-Dieb** (The Pancake Thief): the night before a charity strength
  meet, Lena's protein pancakes are swapped for sweet bakery ones. Max looks guilty,
  but a chalk handprint, a torn page and a jam jar tell another story. You unlock it
  with 125 coins.
- **Die Stimme am Telefon** (The Voice on the Phone): the voice episode, at A2 level.
  Lena's recipe book disappears, and Karin's voicemail says she is ill in bed. Listen to
  what's in the background: bells, a tram, a sausage stand, a gym. Lena reads the
  first scene, and the voicemail plays with one button. Three games use sound:
  click what you hear, a dictation, and saying Jonas's line yourself. You unlock it
  with 180 coins.

## What's inside

- **Story tiles.** The main screen shows one picture tile per story. Locked
  stories show a lock and their price in coins.
- **Picture cards.** The picture is on one side and the German text is on the other.
  Click the card (or press Space or F, or use the Umdrehen button) to read
  the English, and again to go back. Each scene lists its key words with English
  and Slovak meanings, plus a short grammar spotlight.
- **Mini games.** Put a dialogue in order, type the missing word, and (in the pilot and
  the winter and pancake stories) build a sentence from word pieces and unscramble a word. Capital letters don't matter, and
  `ae`/`oe`/`ue`/`ss` work for `ä`/`ö`/`ü`/`ß`. Typing the real letters
  earns a small bonus.
- **Umlaut bar.** Buttons for ä ö ü ß Ä Ö Ü sit under every place where you type an
  answer and on the main screen. A click types the letter at the cursor and copies it
  to the clipboard, so you can also paste it anywhere else.
- **Hints cost a few coins.** You can buy the first letter, how many letters a word
  has, the next line or piece, or the English of a dialogue.
- **German buttons and messages.** The whole game talks German (B1). A few key words
  have an English hover help: Großbuchstabe, Wortstellung, Überspringen, Einrichten
  and Wörterbuch.
- **Wörterbuch (word book).** Every key word you meet is collected here, one entry per
  word in its base form: the article in colour (der green, die pink, das light blue),
  the plural, the English meaning (the Slovak meaning only when the Slowakisch setting
  is on) and the line from the story where the word appeared, with the word marked.
- **Wörter üben (practice tab in the Wörterbuch).** You see the meaning and the story
  line with the word blanked out, and you type the word (nouns with their article).
  Umlaut buttons are under the box. A right answer earns 1 coin per word and day;
  „Lösung zeigen“ shows the answer without coins. Spelling hints use local hunspell
  when it is installed; the game works fully offline.
- **Trophäenregal (trophy shelf).** In Mein Zuhause, a shelf gets one keepsake for
  each solved case (placeholders for now, ready for pixel art).
- **Season badges.** Each story card shows its season (☀️ Sommer, 🍂 Herbst,
  ❄️ Winter, 🌸 Frühling), and the first card of a case opens with a short season line.
- **Stadtplan (town map).** The Pilot „Die verschwundene Tasche“ has a button
  „Stadtplan“ with a painted map of Steyr, Jonas' home town, and a few short facts
  (hover a fact for English).
- **Coins.** You earn coins for reading, playing, replaying (smaller rewards, with
  a bonus for no hints and no mistakes) and for a daily streak. Spend them on
  stories, a bonus last page for each story, and furniture for Jonas' home
  (Mein Zuhause → Einrichten): a hat, a lamp, a gym poster, a plant and a cat. Bought
  items show up in his pixel-art room, and the bonus pictures hang on his wall.
- **Home ladder.** As you earn coins, Jonas moves from a tiny flat to an
  apartment and then to a house. Spending coins never moves him back.
- **Sound (EPISODE 4).** Small Ogg files, played with GStreamer. The speaking game
  records your voice. With [Vosk](https://alphacephei.com/vosk/) and a German model
  installed, it checks the words you say. Without them, you compare your recording with
  Jonas and rate yourself. No microphone? You can rate yourself or skip. Nothing is
  ever sent anywhere.
- **Töne (1.7).** Short original 8-bit sound effects (`data/audio/sfx/`, made with
  `tools/make_sfx.py`): a coin pling when you earn coins, a happy blip for a right answer,
  a soft low buzz for a wrong answer, and a short win jingle when a mini-game is solved or
  a case is finished. They use the same GStreamer playback as the episode sounds; without
  GStreamer the game stays silent. Switch them off with **Töne** in Einstellungen (on by default).
- No settings and no network. Progress is saved in `~/.config/brodetective/`.
  1.0 to 1.4 saves are carried over: you keep your coins, items, words and
  stories, and The Headless Rider stays open if you had started it.

## Requirements

python3, python3-gi, gir1.2-gtk-3.0

For sound (recommended): gir1.2-gstreamer-1.0, gir1.2-gst-plugins-base-1.0,
gstreamer1.0-plugins-base, gstreamer1.0-plugins-good and gstreamer1.0-pulseaudio
(or gstreamer1.0-pipewire).

For the Wörter üben spelling hint (recommended, offline): python3-enchant and
hunspell-de-de (or hunspell-de-at). The game never sends text to the internet.

Optional speech check for the speaking game:

    pip install --user --break-system-packages vosk
    mkdir -p ~/.local/share/brodetective && cd ~/.local/share/brodetective
    wget https://alphacephei.com/vosk/models/vosk-model-small-de-0.15.zip
    unzip vosk-model-small-de-0.15.zip     # about 45 MB

## Install

    sudo apt install ./brodetective_1.7.0_all.deb

or without sudo, into `~/.local`:

    ./install.sh            # ./install.sh uninstall to remove

Run from the source tree with `./run`. Start again with `brodetective --reset`.

## Develop

    <venv>/bin/python tools/make_audio4.py   # re-renders its audio (needs piper-tts, numpy, sox, ffmpeg)
    python3 tools/make_assets.py      # redraws the coin and lock (needs Pillow)
    python3 tools/make_rooms.py       # rebuilds the pixel rooms and item overlays (needs Pillow)
    python3 tools/make_sfx.py        # re-renders the 1.7 8-bit sound effects
    tools/build-deb.sh

The illustrations were generated for this game in a warm, hand-drawn ink and
watercolour storybook style.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## Credits

© 2026 Tux Bros.

## Licence

- **Code** (`src/`, `tools/`, `install.sh`, `run`): MIT License, see [LICENSE](LICENSE).
- **Stories, characters, pictures and sounds** (episode files, `story/`, `drafts/`,
  `data/scenes/`, `data/tiles/`, `data/home/`, `data/maps/`, `art/`, `data/audio/`):
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), credited to Tux Bros.
  See [LICENSE-CONTENT.md](LICENSE-CONTENT.md).

Voices: Piper text-to-speech with the CC0 voices Kerstin and Thorsten. See [CREDITS.md](CREDITS.md).
