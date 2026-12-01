# Progress

| Date | Change | Tested |
|---|---|---|
| 2026-12-01 | Initial files: license, README, rules, progress, gitignore | Nothing to test, no code |
| 2026-12-01 | Unmodified upstream 0.11 imported (Ubuntu package files) | Not run |
| 2026-12-01 | Python 3.12 crash fix, AppIndicator auto-detect, icons on by default | Run on Unity 7, starts and registers |
| 2026-12-01 | Folder-tree menu from `.desktop` files, alphabetical order, 10 s refresh | Menu build checked in script; refresh detection checked, live refresh not observed |
| 2026-12-01 | `--generate-tree` and automatic generation at startup / menu change | Generation and cleanup tested in a temp folder; real install not tested |
| 2026-12-01 | Column menu, middle click on the panel icon | Middle click confirmed live by the maintainer |
| 2026-12-01 | Display name "Modern Menu Indicator" | Starts, name shown in menu not visually checked |
| 2026-12-01 | Renamed command, package, D-Bus name and config dir to `modern-menu-indicator` | Byte-compiled only; not run |

## Planned

- Check that the Ubuntu package files match the upstream 0.11 release exactly.
- Ship own icons and translations, so that the upstream package is not needed.
- Test on Linux Mint and GNOME.
- Check the upstream file headers for additional license terms and separate licenses of icons or translations.
- Remove the menu items leading to the upstream web pages.

## Open questions

- Upstream version used: 0.11 (Ubuntu 0.11-0ubuntu1 files). Confirm against the upstream release.
