#!/bin/sh
# Install or remove BroDetective under ~/.local (no sudo).
# Override the destination with PREFIX=/some/path ./install.sh
#
# Copyright (c) 2026 Tux Bros
# SPDX-License-Identifier: MIT

set -e
ROOT=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
PREFIX="${PREFIX:-$HOME/.local}"
SLUG="brodetective"

BIN="$PREFIX/bin/$SLUG"
DESKTOP="$PREFIX/share/applications/$SLUG.desktop"
ICON="$PREFIX/share/icons/hicolor/scalable/apps/$SLUG.svg"
DATA="$PREFIX/share/$SLUG"

refresh_caches() {
    if command -v update-desktop-database >/dev/null 2>&1; then
        update-desktop-database "$PREFIX/share/applications" 2>/dev/null || true
    fi
    if command -v gtk-update-icon-cache >/dev/null 2>&1; then
        gtk-update-icon-cache -f -t "$PREFIX/share/icons/hicolor" 2>/dev/null || true
    fi
}

install_app() {
    mkdir -p "$PREFIX/bin" "$PREFIX/share/applications" \
             "$PREFIX/share/icons/hicolor/scalable/apps" "$DATA/scenes" \
             "$DATA/tiles" "$DATA/home" "$DATA/maps" "$DATA/audio/ep4"

    install -m755 "$ROOT/src/$SLUG" "$BIN"
    install -m644 "$ROOT/data/$SLUG.desktop" "$DESKTOP"
    # The Xfce panel's PATH has no ~/.local/bin, so use the absolute path.
    sed -i "s|^Exec=$SLUG$|Exec=$PREFIX/bin/$SLUG|" "$DESKTOP"
    install -m644 "$ROOT/data/$SLUG.svg" "$ICON"
    install -m644 "$ROOT/data/$SLUG.svg" "$DATA/$SLUG.svg"
    for f in stories.json episode0.json episode1.json episode2.json episode3.json episode4.json \
             plurals.json detective.jpg tux-bros.jpg coin.png lock.png; do
        install -m644 "$ROOT/data/$f" "$DATA/$f"
    done
    for dir in scenes tiles home maps; do
        for f in "$ROOT"/data/$dir/*.jpg; do
            install -m644 "$f" "$DATA/$dir/$(basename "$f")"
        done
    done
    for f in "$ROOT"/data/home/*.png; do
        install -m644 "$f" "$DATA/home/$(basename "$f")"
    done
    for f in "$ROOT"/data/audio/ep4/*.ogg; do
        install -m644 "$f" "$DATA/audio/ep4/$(basename "$f")"
    done
    # 1.7: 8-bit sound effects
    mkdir -p "$DATA/audio/sfx"
    for f in "$ROOT"/data/audio/sfx/*.wav; do
        install -m644 "$f" "$DATA/audio/sfx/$(basename "$f")"
    done
    refresh_caches

    echo "Installed $SLUG to $PREFIX"
    echo "  $BIN"
    echo "  $DESKTOP"
    echo "If the menu does not show it yet, log out and back in."
}

uninstall_app() {
    rm -f "$BIN" "$DESKTOP" "$ICON"
    rm -rf "$DATA"
    refresh_caches
    echo "Removed $SLUG from $PREFIX"
    echo "Your coins and progress stay in ~/.config/$SLUG/ (delete it to start fresh)."
}

usage() {
    echo "Usage: $0 [install|uninstall]"
    echo "Installs to PREFIX (default: \$HOME/.local). No sudo needed."
}

case "${1:-install}" in
    install)    install_app ;;
    uninstall)  uninstall_app ;;
    -h|--help)  usage ;;
    *)          usage >&2; exit 1 ;;
esac
