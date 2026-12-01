# -*- coding: utf-8 -*-
# Copyright (C) 2026 Antti Raisala
# License: GPL-3.0-or-later (see LICENSE). Part of Modern Menu Indicator,
# a modified version of ClassicMenu Indicator by Florian Diesch.
"""Pick whichever AppIndicator typelib is installed.

Ubuntu 22.04+ / Mint 21+ ship AyatanaAppIndicator3, older systems
AppIndicator3.
"""
import importlib

import gi

gi.require_version('Gtk', '3.0')

AppIndicator3 = None
for _name in ('AyatanaAppIndicator3', 'AppIndicator3'):
    try:
        gi.require_version(_name, '0.1')
        AppIndicator3 = importlib.import_module('gi.repository.' + _name)
        break
    except (ValueError, ImportError):
        continue

if AppIndicator3 is None:
    raise ImportError(
        'No AppIndicator typelib found. Install '
        'gir1.2-ayatanaappindicator3-0.1 (or gir1.2-appindicator3-0.1).')
