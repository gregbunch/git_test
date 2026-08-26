#!/usr/bin/env bash
#
# Install the Rublev Trinity theme into Omarchy 4.
#
#   ./install.sh [PATH_TO_ICON_IMAGE]
#
# With no argument the script looks for the icon in ~/Downloads, then
# ~/Documents. The image becomes the desktop background, and its colours are
# extracted into the theme palette.

set -euo pipefail

THEME_NAME="rublev-trinity"
SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
USER_THEMES="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/themes"
DEST="$USER_THEMES/$THEME_NAME"

die() { printf '\033[31merror:\033[0m %s\n' "$1" >&2; exit 1; }
note() { printf '\033[33m==>\033[0m %s\n' "$1"; }

# --- preflight -------------------------------------------------------------

command -v omarchy-theme-set >/dev/null 2>&1 \
  || die "omarchy-theme-set not found. This installer targets Omarchy 4."

command -v magick >/dev/null 2>&1 || command -v convert >/dev/null 2>&1 \
  || die "ImageMagick not found. Install it with: sudo pacman -S imagemagick"

# --- locate the icon -------------------------------------------------------

IMAGE="${1:-}"

if [[ -z $IMAGE ]]; then
  note "No image given, searching for the icon..."
  while IFS= read -r candidate; do
    IMAGE="$candidate"
    break
  done < <(find "$HOME/Downloads" "$HOME/Documents" -maxdepth 2 \
             \( -iname '*ngels*amre*' -o -iname '*rublev*' -o -iname '*trinity*' \) \
             \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' -o -iname '*.webp' \) \
             2>/dev/null | sort)
fi

[[ -n $IMAGE ]] || die "Could not find the icon. Pass it explicitly: ./install.sh ~/Downloads/your-icon.jpg"
[[ -f $IMAGE ]] || die "No such file: $IMAGE"

note "Using icon: $IMAGE"

# --- stage the theme -------------------------------------------------------

# Copied as a plain directory on purpose. Omarchy strips *.lua from any theme
# it finds a .git directory in, and this theme's rounded corners live in
# hyprland.lua -- so a `git clone` into ~/.config/omarchy/themes would install
# a square-cornered theme with no warning. See docs/theming.md upstream.
note "Installing theme to $DEST"
rm -rf "$DEST"
mkdir -p "$DEST/backgrounds"
cp "$SRC_DIR/$THEME_NAME/icons.theme" "$DEST/icons.theme"

# The background. Named so it sorts first among any wallpapers added later.
ext="${IMAGE##*.}"
cp "$IMAGE" "$DEST/backgrounds/01-trinity.${ext,,}"

# The theme switcher shows this. Center-cropped to the switcher's 16:9 shape.
note "Generating preview..."
IM="$(command -v magick || command -v convert)"
"$IM" "$IMAGE" -resize '1800x1012^' -gravity center -extent 1800x1012 \
  "$DEST/preview.png" 2>/dev/null || note "preview generation skipped"

# --- extract the palette from the real image -------------------------------

note "Extracting palette from the icon..."
python3 "$SRC_DIR/bin/rublev-extract" "$IMAGE" -o "$DEST" --report

# --- activate --------------------------------------------------------------

note "Activating theme..."
omarchy-theme-set "$THEME_NAME"

printf '\n\033[32mDone.\033[0m Rublev Trinity is active.\n'
printf 'Re-run with a different image any time; the palette follows the image.\n'
