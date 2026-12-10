#!/bin/sh
# Build brodetective_<version>_all.deb into the repo's parent-friendly dist folder.
# Copyright (c) 2026 Tux Bros — MIT
set -e
ROOT=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
VERSION=$(sed -n 's/^VERSION = "\(.*\)"/\1/p' "$ROOT/src/brodetective")
OUT="${OUT:-$ROOT/..}"
STAGE=$(mktemp -d)
trap 'rm -rf "$STAGE"' EXIT
P="$STAGE/pkg"
mkdir -p "$P/DEBIAN" "$P/usr/bin" "$P/usr/share/applications" \
  "$P/usr/share/icons/hicolor/scalable/apps" "$P/usr/share/brodetective/scenes" \
  "$P/usr/share/brodetective/tiles" "$P/usr/share/brodetective/home" \
  "$P/usr/share/brodetective/maps" \
  "$P/usr/share/brodetective/audio/ep4" \
  "$P/usr/share/brodetective/audio/sfx" \
  "$P/usr/share/doc/brodetective"

install -m755 "$ROOT/src/brodetective" "$P/usr/bin/brodetective"
install -m644 "$ROOT/data/brodetective.desktop" "$P/usr/share/applications/brodetective.desktop"
install -m644 "$ROOT/data/brodetective.svg" "$P/usr/share/icons/hicolor/scalable/apps/brodetective.svg"
install -m644 "$ROOT/data/brodetective.svg" "$P/usr/share/brodetective/brodetective.svg"
for f in stories.json episode0.json episode1.json episode2.json episode3.json episode4.json plurals.json detective.jpg tux-bros.jpg coin.png lock.png; do
  install -m644 "$ROOT/data/$f" "$P/usr/share/brodetective/$f"
done
install -m644 "$ROOT"/data/scenes/*.jpg "$P/usr/share/brodetective/scenes/"
install -m644 "$ROOT"/data/tiles/*.jpg "$P/usr/share/brodetective/tiles/"
install -m644 "$ROOT"/data/maps/*.jpg "$P/usr/share/brodetective/maps/"
install -m644 "$ROOT"/data/home/*.jpg "$ROOT"/data/home/*.png "$P/usr/share/brodetective/home/"
install -m644 "$ROOT"/data/audio/ep4/*.ogg "$P/usr/share/brodetective/audio/ep4/"
install -m644 "$ROOT"/data/audio/sfx/*.wav "$P/usr/share/brodetective/audio/sfx/"   # 1.7
install -m644 "$ROOT/CREDITS.md" "$P/usr/share/doc/brodetective/CREDITS.md"
install -m644 "$ROOT/debian/copyright" "$P/usr/share/doc/brodetective/copyright"   # DEP-5: MIT + CC BY-NC-SA 4.0
install -m644 "$ROOT/LICENSE" "$P/usr/share/doc/brodetective/LICENSE"
install -m644 "$ROOT/LICENSE-CONTENT.md" "$P/usr/share/doc/brodetective/LICENSE-CONTENT.md"
install -m644 "$ROOT/README.md" "$P/usr/share/doc/brodetective/README.md"
install -m644 "$ROOT/CHANGELOG.md" "$P/usr/share/doc/brodetective/changelog.md"

SIZE=$(du -sk "$P" | cut -f1)
cat > "$P/DEBIAN/control" <<CTRL
Package: brodetective
Version: $VERSION
Section: games
Priority: optional
Architecture: all
Depends: python3, python3-gi, gir1.2-gtk-3.0, python3-enchant, hunspell-de-de | hunspell-de-at
Recommends: gir1.2-gstreamer-1.0, gir1.2-gst-plugins-base-1.0, gstreamer1.0-plugins-base, gstreamer1.0-plugins-good, gstreamer1.0-pulseaudio | gstreamer1.0-pipewire
Installed-Size: $SIZE
Maintainer: Tux Bros <tuxbros@users.noreply.github.com>
Homepage: https://github.com/tuxbros/brodetective
Description: learn German by solving cozy crime cases
 Step into short detective stories and crack each case in German at B1 level.
 Read the clues, solve puzzles and word games, and look up every new word in
 your own Wörterbuch. The first episodes include Slovak help. Earn coins to
 furnish your home and unlock bonus pages. Works fully offline.
CTRL
cat > "$P/DEBIAN/postinst" <<'PI'
#!/bin/sh
set -e
if [ "$1" = configure ]; then
  command -v gtk-update-icon-cache >/dev/null 2>&1 && gtk-update-icon-cache -q -t -f /usr/share/icons/hicolor 2>/dev/null || true
  command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database -q 2>/dev/null || true
fi
exit 0
PI
cp "$P/DEBIAN/postinst" "$P/DEBIAN/postrm"
sed -i 's/configure/remove/' "$P/DEBIAN/postrm"
chmod 755 "$P/DEBIAN/postinst" "$P/DEBIAN/postrm"
find "$P" -type d -exec chmod 755 {} +
dpkg-deb --root-owner-group --build "$P" "$OUT/brodetective_${VERSION}_all.deb" >/dev/null
echo "$OUT/brodetective_${VERSION}_all.deb"
