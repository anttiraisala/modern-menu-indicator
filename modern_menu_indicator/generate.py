# -*- coding: utf-8 -*-
# Copyright (C) 2026 Antti Raisala
# License: GPL-3.0-or-later (see LICENSE). Part of Modern Menu Indicator,
# a modified version of ClassicMenu Indicator by Florian Diesch.
"""Generate a folder tree of launcher symlinks grouped by desktop category.

Existing launchers are never moved or duplicated: if a launcher is already
somewhere in the tree (e.g. because you moved it by hand), it is left alone.
"""
import os

from gi.repository import Gio

# Main categories of the freedesktop menu spec, in priority order.
MAIN_CATEGORIES = [
    ('Game', 'Games'),
    ('Development', 'Development'),
    ('Graphics', 'Graphics'),
    ('AudioVideo', 'Multimedia'),
    ('Network', 'Internet'),
    ('Office', 'Office'),
    ('Education', 'Education'),
    ('Science', 'Science'),
    ('Settings', 'Settings'),
    ('System', 'System'),
    ('Utility', 'Accessories'),
]
OTHER = 'Other'


def folder_for(app):
    cats = set((app.get_categories() or '').split(';'))
    for cat, folder in MAIN_CATEGORIES:
        if cat in cats:
            return folder
    return OTHER


def existing_targets(root):
    """Real paths of every launcher already in the tree."""
    found = set()
    for dirpath, _dirs, files in os.walk(root):
        for f in files:
            found.add(os.path.realpath(os.path.join(dirpath, f)))
    return found


def remove_broken_links(root):
    """Delete symlinks whose target (an uninstalled app) is gone."""
    removed = 0
    for dirpath, _dirs, files in os.walk(root):
        for f in files:
            full = os.path.join(dirpath, f)
            if os.path.islink(full) and not os.path.exists(full):
                os.remove(full)
                removed += 1
    return removed


def generate_tree(root):
    """Create root/<Category>/<app>.desktop symlinks. Returns count added.

    Also removes links to uninstalled applications.
    """
    root = os.path.expanduser(root)
    os.makedirs(root, exist_ok=True)
    remove_broken_links(root)
    have = existing_targets(root)
    added = 0
    for app in Gio.AppInfo.get_all():
        if not isinstance(app, Gio.DesktopAppInfo):
            continue
        path = app.get_filename()
        if not path or not app.should_show():
            continue
        if os.path.realpath(path) in have:
            continue
        folder = os.path.join(root, folder_for(app))
        os.makedirs(folder, exist_ok=True)
        link = os.path.join(folder, os.path.basename(path))
        if os.path.lexists(link):
            continue
        os.symlink(path, link)
        added += 1
    return added
