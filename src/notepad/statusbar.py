#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=
Project: Python Notepad (Tkinter)
File: statusbar.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from pathlib import Path

from .constants import APP_NAME


class StatusBar(ttk.Frame):
    def __init__(self, master: tk.Misc, *, text_widget: tk.Text):
        super().__init__(master)
        self.text = text_widget

        self.var_file = tk.StringVar(value=f"{APP_NAME} — Untitled")
        self.var_lc = tk.StringVar(value="Ln 1, Col 1")
        self.var_modified = tk.StringVar(value="Saved")

        ttk.Label(self, textvariable=self.var_file).pack(side=tk.LEFT, padx=6)
        ttk.Label(self, textvariable=self.var_modified).pack(side=tk.RIGHT, padx=6)
        ttk.Label(self, textvariable=self.var_lc).pack(side=tk.RIGHT)

        self.text.bind("<KeyRelease>", self._update_cursor)
        self.text.bind("<<Modified>>", self._on_modified)

    def set_file(self, path: Path | None):
        name = "Untitled" if path is None else Path(path).name
        self.var_file.set(f"{APP_NAME} — {name}")

    def _update_cursor(self, _evt=None):
        line, col = self.text.index(tk.INSERT).split(".")
        self.var_lc.set(f"Ln {int(line):d}, Col {int(col)+1:d}")

    def _on_modified(self, _evt=None):
        # When the Text widget is modified, the modified flag toggles True.
        self.var_modified.set("Modified")
        self.text.edit_modified(False)

    def mark_saved(self):
        self.var_modified.set("Saved")
