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
- Do not reuse the upstream package or command name `classicmenu-indicator`, to avoid clashes with the distribution package.
