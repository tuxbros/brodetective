# Changelog

## 1.8.1 (2026-12-12)

A small fix. Made by Tux Bros.

- **Wörterbuch:** fixed the Wörterbuch button not opening once you had collected at
  least one word. The dictionary and the „Wörter üben“ tab now open as before.

## 1.8.0 (2026-12-11)

The picture and reading update. Made by Tux Bros.

- **13 refreshed pictures** so the characters look the same in every case: Jonas, Tomáš
  (blond buzz cut) and Max (the big bodybuilder) now match the Pilot everywhere
  (`pilot1`, `pilot4`, `pilot5`, `scene7`, `winter3`, `winter4`, `winter6`, `winter8`,
  `pal4`, `pal5`, `bonus-ep3`, `voice6`, `bonus-ep4`). Small picture mistakes are fixed
  (a six-finger chalk print, a floor lamp in the gym, the plates on the 140 kg bar,
  stray people and objects).
- **Story card colours:** Standard keeps the warm cream card. Winter now has an icy card
  with navy text, so the story reads well on the light Winter background.
- **Easier reading:** the story text keeps its 1.6 size (17 px) and gets about 1.5 line
  spacing. The key words of each card are marked right in the German text: bold, with a
  dotted underline, in deep plum on the cream card and in blue (`#1F5FA8`) on the icy card.
  The Wichtige Wörter list uses the same colour. No new settings.
- **Picture descriptions:** every story and bonus picture (45 in total) has a short German
  description (`"alt"` in `data/episode*.json`). The picture passes it to screen readers
  as its accessible name and description (ATK / AT-SPI).
- „Die Stimme am Telefon“ is now an autumn (Herbst) case, like its pictures with coats,
  scarves and autumn leaves.

## 1.7.0 (2026-12-10)

The Wörterbuch update. Made by Tux Bros.

- **Über BroDetective** works again: logo, name, version, „Erstellt von: Tux Bros“,
  license, voices and a link to the project page (1.6 showed only the Schließen button).
- Story cards: the text card is exactly as tall as the picture, so both bottoms line up.
  The text size is unchanged; text, key words and grammar note scroll together.
- **Wörterbuch** (was Vokabelheft): one entry per word in its base form, the article in
  colour (der green, die pink, das light blue), the plural, the English meaning (Slovak only
  with the Slowakisch setting on) and the line from the story where the word was met, with
  the word marked. The writing box has a purple frame and a thin purple line under the title.
- The old "write your own sentence" box is gone from the Wörterbuch, together with
  „Kenne ich“ and the „Gelernte Wörter zeigen“ switch. Coins and umlaut bonuses for
  words now come only from Wörter üben. The LanguageTool code is removed.
- Season lines: Sommer „… die Bros essen Eis im sonnigen Österreich.“ and Herbst
  „… draußen liegt dichter Nebel.“ The Reiter keeps its 31-October line.
- New tab **Wörter üben**: the meaning and the story line with a gap; type the word (nouns
  with article). Umlaut buttons, 1 coin per word and day, „Lösung zeigen“ without coins.
  Spelling help is offline only (local hunspell); no LanguageTool any more.
- **Trophäenregal** in Mein Zuhause: one keepsake per solved case (placeholders for now; a
  picture at data/trophies/<ep>.png replaces one).
- **Season badges** on the story cards (☀️ Sommer, 🍂 Herbst, ❄️ Winter, 🌸 Frühling) and a
  season line on the first card of each case. No filter chips yet.
- **Stadtplan** for the Pilot: the painted Steyr map with four short facts (hover = English).
- „Der kopflose Reiter“: new Halloween atmosphere lines (pumpkins, costumes, „Süßes oder
  Saures!“, a mask with its price tag, a late Halloween party). The story is unchanged.
- Fix: the Slowakisch switch no longer turns the open card into 1/1 (Weiter became Beenden).
- **Töne**: short original 8-bit sound effects in `data/audio/sfx/` (synthesised with
  `tools/make_sfx.py`, no samples): `coin.wav` when coins are earned (story cards, mini-games,
  Wörter üben), `right.wav` for a right answer and `wrong.wav` (soft low buzz) for a wrong one
  in the mini-games and Wörter üben, and `win.wav` when a mini-game is solved or a case is
  finished. They play through their own GStreamer playbin, so they never cut off the episode
  voices; without GStreamer everything stays silent. New switch **Töne** in Einstellungen,
  on by default. `click.wav` is included but not used yet. `install.sh` and
  `tools/build-deb.sh` install `data/audio/sfx`.
- **Licence split** before the GitHub release: the code (`src/`, `tools/`, `install.sh`,
  `run`) stays MIT (LICENSE). Stories, characters, pictures and sounds are CC BY-NC-SA 4.0,
  credited to Tux Bros (new LICENSE-CONTENT.md, with the official link). The Debian
  copyright file is now in machine-readable DEP-5 format and lists both licences;
  `tools/build-deb.sh` also installs LICENSE and LICENSE-CONTENT.md. The About window says
  „Code: MIT · Geschichten & Bilder: CC BY-NC-SA 4.0“.

## 1.6.0 (2026-12-08)

Small polish before the release.

- Pilot renamed to **Die verschwundene Tasche** (The Missing Bag).
- Info opens our own German window **Über BroDetective**: logo, name, version,
  „Erstellt von: Tux Bros“, „MIT-Lizenz. Das Spiel wird ohne jede Gewährleistung bereitgestellt.“ and
  „Stimmen: Piper (Open Source). Danke!“. The voice-model and sound details stay in CREDITS.md.
- The Umlaute bar under Mein Zuhause on the main screen is gone. The umlaut buttons stay
  in the Vokabelheft and the typing games.
- Story text card: fills the free height down to the button row again (the 1.5 height cap
  is gone). The text scrolls only when it still does not fit.
- Mein Zuhause panel on the main screen: more space between the house and the room.
- „Jonas' Weg zum Traumhaus“: a second line, „Du musst kein Zuhause kaufen: Jonas zieht
  automatisch um, sobald du genug verdient hast.“ Only the home Jonas lives in now can be
  clicked; it opens Mein Zuhause. The automatic move at 220 and 500 earned coins is unchanged.
- New gear button **Einstellungen** in the header, with two settings: a **Slowakisch**
  switch (shows or hides the Slovak meanings on the story cards and in the Vokabelheft)
  and a **Design** picker: Standard (the look so far) or **Winter ❄️** (the Winter colours
  of Emoji Pick). Both choices are saved in the profile.
- Package (not built): the approved description from drafts/package-description.md;
  python3-enchant and hunspell-de-de are Depends now.

## 1.5.0 (2026-12-06)

German everywhere, a real home for Jonas, and a stricter but friendlier word book.
UI German from the UI strings table (drafts/ui-strings-de-v1.md); extra strings in
drafts/ui-strings-de-v2-extra.md wait for proofreading.

### German UI
- All buttons, titles and messages are German. English hover help only for
  Großbuchstabe, Wortstellung, Überspringen (keine Münzen), Einrichten and Vokabelheft.
  The app name stays BroDetective; the stories are unchanged.
- The header is the same on every screen: Geschichten on the left, where you are under
  the title, and Münzen, Vokabelheft, Mein Zuhause and Info on the right.
- Only the coins you can spend are shown. The lifetime total stays inside the game and
  only moves the home bar.

### Main screen
- Stories in two columns that scroll; the next locked story comes right after the ones
  you can play. Locked buttons are grey outlines with a lock and still say how many
  coins are missing. Rounded corners on the pictures.
- Mein Zuhause is a fixed, clickable panel: the house outside, and Jonas' pixel room
  under it.

### Mein Zuhause
- The shop is now „Einrichten“ inside the home. Items appear in the pixel room only
  once you buy them (new pixel rooms for all three homes, with the green coat and the
  hat on a hanger).
- „Bonusbilder“: every bonus picture you own hangs in the home (corkboard, frames or a
  gallery wall, by home). Click one for a big view, Weiter for the next.

### Stories and games
- Story pages: a bigger picture without black bars that follows the window size, and a
  text card of capped height.
- Gap game: three sentences per page, the Meaning hint is replaced by „Wie viele
  Buchstaben?“, and Prüfen is a solid purple button.
- Umlaut buttons on every typing exercise.

### Vokabelheft
- One good sentence and the word is learned (old saves: practised words move to learned).
- The check starts when the sentence ends with . ! or ?: at least five words, a
  conjugated verb, the word in any form (split separable verbs and strong-verb forms
  count, reflexive verbs need their pronoun), and not a copy of the story's sentence.
  ae/oe/ue/ss always count as umlauts. A missing capital letter is only a soft hint.
- Offline spelling with hunspell (python3-enchant + hunspell-de-de, Recommends);
  compounds like Hantelbank are fine. Optional grammar check with a LanguageTool server
  on this computer only (BRODETECTIVE_LANGUAGETOOL, default http://127.0.0.1:8081);
  nothing is ever sent to the internet.
- The message clears when the field is empty or the word changes; a neutral prompt
  shows until then. „Münze für heute schon bezahlt“ is grey. „Umlaut-Bonus: +1 Münze“
  only when the sentence needs an umlaut and you typed the real letter (once per word
  per day).

### Story text and art
- EPISODE 1: Jonas' pocket watch has stopped (scene 4), and Herr Falk says the green
  light in the sky was not him (scene 7). New glosses: seltsam, wohl, wechseln.
- EPISODE 4 bonus page „Ein Rezept mehr“ (20 Münzen) with a new picture, A2 German in
  drafts/ep4-bonus.md.
- Pilot scene 1: new gym picture with one woman simply looking in the mirror.

### Credits
- Just „Tux Bros“ everywhere: About, main screen, README, CREDITS, LICENSE and package.

The proofreading of the 1.5 extra UI strings and the EPISODE 4 bonus page
is in this build (drafts/ep4-bonus.md, drafts/ui-strings-de-v2-extra.md).

## 1.4.1 (2026-12-04)

German review, and Krapfen art.

- Scene text now uses prose instead of speaker labels: „Karin sagt:“, „Jonas sagt:“,
  „Max sagt:“, „Jonas lacht:“, and „Aus dem Lautsprecher kommt eine Stimme:“
  (with a new gloss for der Lautsprecher). Labels stay only in the TTS script.
- Scene 7: „Ich wollte dein Palatschinken-Rezept lernen.“
- Max's line starts „Am Samstag schließt …“
- Scene 1 art: Karin's sign and stall show Austrian Krapfen (round, no hole,
  dusted with icing sugar, apricot jam peeking out).
- English translations and grammar notes follow the German review. The games
  and the voiced clips are unchanged.

## 1.4.0 (2026-12-04)

A voice episode. Made by Tux Bros.

### New story: Die Stimme am Telefon (The Voice on the Phone), EPISODE 4
- An A2 story told by Lena in the first person. Her grandma's red recipe book
  vanishes from her market stall, and a voicemail from Karin says she is ill at home.
  But the background of the message gives her away. 8 picture scenes, 7 games.
  Unlock it with 180 coins.
- Sound only where it matters: Lena reads the first scene, and scene 2 has a big
  "Play voicemail" button. In the voicemail, Karin's message is followed by the clues,
  one after another: church bells, the tram's ding-ding, the sausage stand, and a
  barbell drop with a gym announcement. All other scenes are text only.
- New games:
  - **Click what you hear**: play a sound from the voicemail and pick 1 of 3.
  - **Dictation**: Play and Slow buttons, the umlaut bar, and a forgiving check like
    the gap game (spaces, ae/oe/ue/ss and capitals don't matter). Wrong words are
    pointed out by number, not given away.
  - **Speak Jonas's line**: record yourself with the microphone. If Vosk and a German
    model are installed, the game listens and checks your words. Otherwise, play your
    recording and then Jonas, and rate yourself. With no microphone the game says so
    and you can rate yourself or skip. It never crashes.
- The usual dialogue order, gap, puzzle and scramble games too. There's no bonus page
  in this episode.
- All speech was rendered ahead of time with Piper (CC0 voices Kerstin and Thorsten) and
  ships as small Ogg files, so no text-to-speech is needed on your computer.
  All sound effects were made for the game (CC0). See CREDITS.md.
- Playback and recording use GStreamer (recommended by the package, not required).
  Without it the app works as before and the sound buttons explain what to install.
- About shows the voice and sound credits.
- 1.0 to 1.3 saves carry over; the new story starts locked.

## 1.3.1 (2026-12-04)

German and story fixes for EPISODE 3.

- Scene 4: the repeated “Kreide, die Kreide” line is now “Das ist Kreide. Sportler
  benutzen sie für einen guten Griff.”
- Scene 5: “Da war das Licht schon aus!” in place of “nach dem Licht-aus”, and the
  barbell is “die Langhantel”.
- Max's Würstelstand receipt is 22:40, the same minute as the torn page, and Jonas
  spells out that Max was at the stand then.
- Scene 2: Max still eats two more pancakes (“Trotzdem isst er noch zwei”), so the
  three pancakes in scene 3 add up.
- Scene 7: in the morning Jonas follows chalk marks from the fridge to the cold
  room and finds the bag; Markus arrives in the afternoon.
- Scene 8 no longer claims all thirty fake pancakes are still there.
- English translations and grammar notes follow the German review. The games
  and the bonus page are unchanged.


## 1.3.0 (2026-12-04)

A new episode, made together by Tux Bros.

### New story: Der Palatschinken-Dieb (The Pancake Thief)
- A detective story for B1 at the Stadtgym, the night before the Kraft-Abend
  charity strength meet: Lena's thirty protein pancakes vanish from the fridge,
  and a full tray of sweet wheat pancakes takes their place. 8 picture scenes,
  a dialogue-order game, a missing-word game, a sentence puzzle and a word
  scramble.
- Two clue chains: the chalk handprint on the fridge, the torn sign-in page and the
  140 kg left on the bar; and Lena's strawberry jam, her recipe card and the bakery
  wrapper. Max is the red herring, and he eats the evidence in the end.
- Its repetition words (die Ausrede, der Beweis, der Zusammenhang, die Absicht,
  das Ergebnis, überzeugt, der Zweck, zuverlässig and more) and the glossed extras,
  including der Topfen and die Geheimzutat, go into the word book with English and
  Slovak meanings. Words that other stories already have are not listed twice.
- Unlocked with 125 coins. It plays for the same coins as the winter story.
- A locked bonus last page, "Der letzte Beweis" (20 coins).
- Saves from 1.0, 1.1 and 1.2 carry over unchanged; the new story starts locked.

### Umlaut quick-copy bar
- A small bar of buttons for ä ö ü ß Ä Ö Ü. Click one to type it at the cursor of
  the text box you are in (it replaces any selected text) and copy it to the
  clipboard at the same time, with a tiny "Copied ä" note.
- It shows under the missing-word game, the letter scramble and the word book
  sentence box, and also on the main screen, so you can copy a letter to use
  outside the game. No settings.

## 1.2.0 (2026-12-04)

The proofreading of the pilot and The Headless Rider is included.

The winter story, plus everything from the 1.1 work (1.1.0 was built but never
released on its own).

### New story: Die Spur im Schnee (The Trail in the Snow)
- A winter detective story for B1 at a snowy Christkindlmarkt: 8 picture scenes,
  a dialogue-order game, a missing-word game, a sentence puzzle and a word
  scramble.
- Its 10 repetition words (der Zweck, sich gewöhnen an, die Absicht, überzeugt,
  ausreichend, die Mahlzeit, zuverlässig, die Ausrede, das Ergebnis, der
  Zusammenhang) and the glossed extras go into the word book with English and
  Slovak meanings. Words that other stories already have are not listed twice.
- Unlocked with 125 coins. It plays for the same coins as the pilot.
- A locked bonus last page, "Mausis Bett" (20 coins).

### From 1.1
- New free pilot story: **Der Fall der verschwundenen Tasche** (The Case of the Missing Bag).
  It has 8 scenes and 4 mini games.
- New main screen with one picture tile per story. Locked stories show a lock
  and a coin price. The Headless Rider costs 110 coins.
- New mini games: build a sentence from word pieces, and unscramble a word.
- Hints in the games, paid with coins: first letter, English meaning, next line or piece.
- New word book: every key word with English and Slovak meanings. Write your own
  sentence to earn 1 coin per word per day. A word retires after 3 good sentences,
  or straight away with "I know it".
- Replays pay smaller rewards once a day, with a bonus for no hints and no mistakes.
- Daily streak bonus, and a small bonus for typing real ä/ö/ü/ß.
- A bonus last page for each story, unlocked with coins.
- New office items in the shop: a gym poster, a plant and a cat.
- Home ladder: Jonas moves from a tiny flat to an apartment and then a house.
- About screen: credits only Tux Bros.
- Fixed: clicking the card did not always flip it, because the scrolled text
  took the clicks. Added a Flip / Umdrehen button and the Space/F keys.
- 1.0 progress is carried over: coins and items are kept, and The Headless Rider
  stays unlocked if it was started or finished. 1.1 saves open unchanged.

## 1.0.0

- First release: Der kopflose Reiter (The Headless Rider), 8 scenes, two mini
  games, and coins for a hat and a lamp.
