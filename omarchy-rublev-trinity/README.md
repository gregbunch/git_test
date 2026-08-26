# Rublev Trinity — an Omarchy 4 theme

A theme for Omarchy 4 (quattro) built from Andrei Rublev's *Trinity*
(*The Hospitality of Abraham* / *Angels at Mamre*, c. 1411–1425). The icon is
the desktop background, and the palette that colours the terminal, VS Code,
btop, Neovim, Helix, Chromium and the Omarchy shell is extracted from that same
image. Corners are rounded to match the stock **Solitude** theme.

## Install

```bash
git clone <this-repo>
cd omarchy-rublev-trinity
./install.sh ~/Downloads/Angelsatmamre-trinity-rublev-1410.jpg
```

Run it with no argument and it will look for the icon in `~/Downloads` and
`~/Documents` by name. Any image works — the palette follows whatever you pass.

Requires Omarchy 4 and ImageMagick (`imagemagick` is already in Omarchy's base
package set).

### Why an installer instead of `omarchy theme install <url>`

Omarchy treats a theme directory containing `.git` as untrusted and strips
every `*.lua` file from it during staging. This theme's rounded corners live in
`hyprland.lua`, so installing it by git clone would silently give you a
**square-cornered** theme. `install.sh` copies plain files into
`~/.config/omarchy/themes/rublev-trinity/`, which Omarchy stages in full.

## The palette

`bin/rublev-extract` quantises the image with ImageMagick, then sorts the
dominant colours into semantic roles:

| Role | Source in the icon |
|------|--------------------|
| backgrounds | the umber shadows and outlines |
| foregrounds | the aged parchment and cream highlights |
| `accent` / `yellow` | the gold-leaf ground |
| `blue` | the central angel's lapis himation |
| `red` | the russet-wine chiton |
| `green` | the verdigris robe of the right angel |
| `magenta` | the rose-lilac of the left angel |
| `cyan` | the pale blue-green of the distant hills |

Window borders use a 45° gradient from the gold ground into the lapis blue —
the icon's two signature colours.

### Legibility

Raw dominant colours are almost never readable as a terminal palette; an icon
in aged gold and umber yields low-contrast mud. So after extraction every role
is solved against a contrast floor measured on the actual background:

- ANSI normal colours target **5:1** (WCAG AA floor 4.5:1)
- ANSI bright colours target **8:1**
- comments and dividers clear **3.2:1**

Rather than pinning a fixed lightness, the extractor *solves* for the lightness
that hits the target, so each hue sits where it naturally belongs — yellows
land light, blues land deep — at matched perceived weight. A pigment already
above its floor is never darkened, which is why the gold survives as its true
`#b08d57` instead of being flattened to olive.

Check any build:

```bash
python3 bin/rublev-extract ~/Downloads/icon.jpg --report
```

## Layout

```
rublev-trinity/          the theme, copied to ~/.config/omarchy/themes/
  colors.toml            generated — drives every app's colours
  hyprland.lua           generated — borders + rounding (6, power 3)
  icons.theme            Yaru-wartybrown
  backgrounds/           the icon
bin/rublev-extract       the extractor
reference/               fallback pigment histogram (see below)
install.sh
```

`colors.toml` and `hyprland.lua` are the only files this theme ships. Omarchy
generates the other seventeen app configs — Alacritty, Ghostty, foot, kitty,
btop, Neovim, Helix, Chromium, Obsidian, the shell, and a full VS Code colour
theme — from `colors.toml` at activation. Deliberately no `vscode.json`: that
file would point VS Code at a *third-party extension* instead, and the
generated theme is the one carrying the icon's actual colours.

## Rounding

Omarchy's default is `rounding = 0`. Solitude sets `rounding = 6` with
`rounding_power = 3`; this theme matches it. To change:

```bash
python3 bin/rublev-extract IMAGE -o rublev-trinity/ --rounding 10
omarchy-theme-set rublev-trinity
```

## On the committed palette

The `colors.toml` in this repo was generated from
`reference/trinity-pigments.hist` — a documented model of the icon's colour
areas in its present, aged state — because the machine that built this theme
could not reach the image. **Running `install.sh` regenerates it from your
actual file**, which is the intended path. The two agree closely, but your scan
is the authority.

## Credit

*Trinity* by Andrei Rublev is in the public domain; the icon is held at the
State Tretyakov Gallery, Moscow.
