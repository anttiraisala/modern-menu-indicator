# Working rules

- Everything in this repository is written in English.
- Do not implement or change anything until the maintainer explicitly asks for it.
- Announce every commit and push, and wait for the go-ahead.
- Default branch: `master`. Never force-push. Never commit secrets.
- Keep `README.md`, `CLAUDE.md` and `PROGRESS.md` up to date in the same commit as the change.
- Never claim something was tested if it was not.

# Decisions

- License: GPL-3.0-or-later, as required by the upstream program (not MIT).
- Keep the copyright and license notices of Florian Diesch. Add notices for modifications beside them, with the date.
- Add the unmodified upstream code first, then the modifications as separate commits.
- Planned: remove menu items that lead to the original author's web pages. Keep the attribution, and any legal notices in the About dialog.
- The name is `modern-menu-indicator` everywhere (command, package `modern_menu_indicator`, config
  dir, D-Bus name `io.github.anttiraisala.ModernMenuIndicator`). Exception: the icon names and the
  translation domain refer to files of the upstream distribution package and keep its name.
- Commits by the maintainer use only his personal email address, antti.raisala@gmail.com.

# Technical notes

Small Python/GTK3 app (about 1400 lines), developed on Ubuntu 24.04 with Unity 7 (X11), Python 3.12.
The development environment had no screen access, so GUI behaviour was checked by reading the Unity
indicator service over D-Bus and by the maintainer trying it live.

Verified by running: starts on Python 3.12 and registers with indicator-application; menu build,
nested folders, icons, alphabetical order, `--generate-tree` (idempotent, removes broken links),
column layout calculation; middle click on the panel icon opens the column menu (confirmed live).

Constraints found:
- The panel draws the indicator menu itself (dbusmenu), so columns are impossible there. The column
  menu is a separate `Gtk.Menu` popup built in `popup_column_menu()`. A left click gives the
  app no usable event (`show`/`map`/`realize` fire only at startup).
- `menu.popup_at_pointer(None)` fails without an event; the classic `menu.popup(None, None, None,
  None, 0, time)` is used.
- Do not run `pkill -f <path>` from a shell command that contains the same path; it kills itself.

Not tested: Linux Mint / Cinnamon, GNOME (icon registration, middle click, popup placement on
Wayland), the preferences dialog (still edits only a single `folder_menu_root`), autostart after
re-login, automatic refresh after a real application install.

Commands given to the user must use absolute paths.

