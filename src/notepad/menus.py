#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=
Project: Python Notepad (Tkinter)
File: menus.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================
"""
from __future__ import annotations

import tkinter as tk
from tkinter import Menu


def build_menubar(root: tk.Tk, actions: dict[str, callable]) -> Menu:
    menubar = Menu(root)

    # File menu
    file_menu = Menu(menubar, tearoff=0)
    file_menu.add_command(label="New", accelerator="Ctrl+N", command=actions["new_file"])
    file_menu.add_command(label="Open...", accelerator="Ctrl+O", command=actions["open_file"])
    file_menu.add_command(label="Save", accelerator="Ctrl+S", command=actions["save_file"])
    file_menu.add_command(label="Save As...", accelerator="Ctrl+Shift+S", command=actions["save_as"])
    file_menu.add_separator()
    file_menu.add_command(label="Exit", accelerator="Alt+F4", command=actions["exit_app"])
    menubar.add_cascade(label="File", menu=file_menu)

    # Edit menu
    edit_menu = Menu(menubar, tearoff=0)
    edit_menu.add_command(label="Undo", accelerator="Ctrl+Z", command=actions.get("undo"))
    edit_menu.add_command(label="Redo", accelerator="Ctrl+Y", command=actions.get("redo"))
    edit_menu.add_separator()
    edit_menu.add_command(label="Cut", accelerator="Ctrl+X", command=actions["cut"])
    edit_menu.add_command(label="Copy", accelerator="Ctrl+C", command=actions["copy"])
    edit_menu.add_command(label="Paste", accelerator="Ctrl+V", command=actions["paste"])
    edit_menu.add_command(label="Delete", accelerator="Del", command=actions["delete"])
    edit_menu.add_separator()
    edit_menu.add_command(label="Find...", accelerator="Ctrl+F", command=actions["find"])
    edit_menu.add_command(label="Select All", accelerator="Ctrl+A", command=actions["select_all"])
    edit_menu.add_command(label="Time/Date", accelerator="F5", command=actions["time_date"])
    menubar.add_cascade(label="Edit", menu=edit_menu)

    # Help menu
    help_menu = Menu(menubar, tearoff=0)
    help_menu.add_command(label="About Notepad", command=actions["about"])
    menubar.add_cascade(label="Help", menu=help_menu)

    root.config(menu=menubar)
    return menubar
