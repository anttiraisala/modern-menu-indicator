# Modern Menu Indicator

A modernised application menu for the Linux panel, based on ClassicMenu Indicator.

## For use with AI

- Clone: `git clone https://github.com/anttiraisala/modern-menu-indicator.git` (default branch `master`)
- Rules for AI assistants: [CLAUDE.md](CLAUDE.md)
- Project status: [PROGRESS.md](PROGRESS.md)

## Status

Working on Ubuntu with Unity 7 (X11, Python 3.12). Not yet tested on Linux Mint or GNOME.

Changes compared with upstream ClassicMenu Indicator 0.11:

- Python 3.11+ crash fixed (`gettext.bind_textdomain_codeset` was removed); no `pkg_resources`.
- `AyatanaAppIndicator3` or `AppIndicator3` is detected automatically.
- Menu icons are on by default.
- "Simple Menu" mode reads folder trees of `.desktop` files (nested folders become submenus), sorted
  alphabetically by displayed name. Roots: `~/Launchers` and `~/Desktop`
  (`folder_menu_root`, `folder_menu_roots` in `~/.config/modern-menu-indicator/config.json`).
- `--generate-tree DIR` fills DIR with symlinks to all installed applications, grouped by category.
  It runs at startup and when the system menu changes (`"autogenerate": false` disables it).
  Links to uninstalled applications are removed; links moved by hand are left alone.
- The folder trees are polled every 10 seconds and the menu refreshes by itself.
- Column menu: long lists are split into columns to fit the screen. Middle click on the panel icon
  or `--show-menu` opens it.
- Display name changed to "Modern Menu Indicator".

Requirements: `python3-gi`, `python3-dbus`, `gir1.2-gtk-3.0`, `gir1.2-gmenu-3.0` and one of
`gir1.2-ayatanaappindicator3-0.1` or `gir1.2-appindicator3-0.1`. GNOME also needs an AppIndicator
shell extension.

Run: `/path/to/repo/bin/modern-menu-indicator`

The icons and translations come from the distribution package `classicmenu-indicator`; without it
the panel icon is missing and the texts are in English.

Settings from before the rename are not moved automatically:

    cp -n ~/.config/classicmenu-indicator/config.json ~/.config/modern-menu-indicator/

(create the target directory first, and update the path in any autostart `.desktop` file).

## Target desktops

Ubuntu with Unity 7, Linux Mint and GNOME. Only Unity 7 has been tested with code from this repository.

## Origin

Based on [ClassicMenu Indicator](https://www.florian-diesch.de/software/classicmenu-indicator/) by Florian Diesch (original download location). Modified version by Antti Raisala, 2026-12-01.

## License

GNU General Public License, version 3 or later (GPL-3.0-or-later). See [LICENSE](LICENSE).
This program comes with no warranty.
