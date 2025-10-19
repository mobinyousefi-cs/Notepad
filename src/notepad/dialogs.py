#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=
Project: Python Notepad (Tkinter)
File: dialogs.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from .constants import APP_NAME


class FindDialog(tk.Toplevel):
    def __init__(self, master: tk.Misc, on_find):
        super().__init__(master)
        self.title("Find")
        self.resizable(False, False)
        self.transient(master)
        self.grab_set()

        self.var_query = tk.StringVar()
        self.var_match_case = tk.BooleanVar(value=False)

        frm = ttk.Frame(self, padding=10)
        frm.grid(row=0, column=0, sticky="nsew")

        ttk.Label(frm, text="Find what:").grid(row=0, column=0, sticky="w")
        ent = ttk.Entry(frm, textvariable=self.var_query, width=30)
        ent.grid(row=0, column=1, padx=(6, 0))
        ent.focus_set()

        chk = ttk.Checkbutton(frm, text="Match case", variable=self.var_match_case)
        chk.grid(row=1, column=1, sticky="w", pady=(4, 8))

        btns = ttk.Frame(frm)
        btns.grid(row=0, column=2, rowspan=2, padx=(10, 0))
        ttk.Button(btns, text="Find Next", command=lambda: on_find(self.query, self.match_case)).grid(
            row=0, column=0, sticky="ew"
        )
        ttk.Button(btns, text="Close", command=self.destroy).grid(row=1, column=0, sticky="ew", pady=(6, 0))

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

    @property
    def query(self) -> str:
        return self.var_query.get()

    @property
    def match_case(self) -> bool:
        return self.var_match_case.get()


def show_about(master: tk.Misc) -> None:
    messagebox.showinfo(
        f"About {APP_NAME}",
        f"{APP_NAME}\n\nA lightweight Notepad clone built with Python and Tkinter.\n\n© 2025 Mobin Yousefi — MIT License",
        parent=master,
    )
