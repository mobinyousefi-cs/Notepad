#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=
Project: Python Notepad (Tkinter)
File: app.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================
"""
from __future__ import annotations

from pathlib import Path
import tkinter as tk
from tkinter import ttk

from .constants import APP_NAME, DEFAULT_FILE_NAME
from .menus import build_menubar
from .statusbar import StatusBar
from .dialogs import FindDialog, show_about
from .edit_ops import insert_time_date, delete_selection_or_char, select_all
from .file_ops import (
    read_text_file,
    write_text_file,
    ask_open_path,
    ask_save_path,
    confirm_discard_changes,
)


class NotepadApp(ttk.Frame):
    def __init__(self, master: tk.Tk, *, start_file: Path | None = None):
        super().__init__(master)
        self.master.title(APP_NAME)
        self.pack(fill=tk.BOTH, expand=True)

        # State
        self.current_path: Path | None = None
        self._last_find: tuple[str, bool] | None = None

        # Text Area
        self.text = tk.Text(
            self,
            wrap=tk.NONE,
            undo=True,
            maxundo=-1,
            tabs=(32,),
        )
        y_scroll = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.text.yview)
        x_scroll = ttk.Scrollbar(self, orient=tk.HORIZONTAL, command=self.text.xview)
        self.text.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set, font=("Consolas", 11))

        # Layout
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        self.text.grid(row=0, column=0, sticky="nsew")
        y_scroll.grid(row=0, column=1, sticky="ns")
        x_scroll.grid(row=1, column=0, sticky="ew")

        # Status bar
        self.status = StatusBar(self, text_widget=self.text)
        self.status.grid(row=2, column=0, columnspan=2, sticky="ew")

        # Menu & actions
        actions = {
            "new_file": self.action_new,
            "open_file": self.action_open,
            "save_file": self.action_save,
            "save_as": self.action_save_as,
            "exit_app": self.action_exit,
            "cut": lambda: self.text.event_generate("<<Cut>>"),
            "copy": lambda: self.text.event_generate("<<Copy>>"),
            "paste": lambda: self.text.event_generate("<<Paste>>"),
            "delete": lambda: delete_selection_or_char(self.text),
            "find": self.action_find,
            "select_all": lambda: select_all(self.text),
            "time_date": lambda: insert_time_date(self.text),
            "about": lambda: show_about(self),
            "undo": lambda: self.text.event_generate("<<Undo>>"),
            "redo": lambda: self.text.event_generate("<<Redo>>"),
        }
        build_menubar(master, actions)

        # Shortcuts
        self._bind_shortcuts()

        # Optionally open start file
        if start_file:
            self._open_path(start_file)
        self.status.set_file(self.current_path)

    # ----- Actions ---------------------------------------------------------------------
    def action_new(self):
        if self._maybe_discard():
            self.text.delete("1.0", tk.END)
            self.current_path = None
            self.status.set_file(self.current_path)
            self.status.mark_saved()

    def action_open(self):
        if not self._maybe_discard():
            return
        path = ask_open_path(self.current_path)
        if path:
            self._open_path(path)

    def action_save(self):
        if self.current_path is None:
            self.action_save_as()
        else:
            write_text_file(self.current_path, self.text.get("1.0", tk.END))
            self.status.mark_saved()

    def action_save_as(self):
        path = ask_save_path(DEFAULT_FILE_NAME, self.current_path)
        if path:
            self.current_path = path
            write_text_file(path, self.text.get("1.0", tk.END))
            self.status.set_file(self.current_path)
            self.status.mark_saved()

    def action_exit(self):
        if self._maybe_discard():
            self.master.destroy()

    def action_find(self):
        def do_find(query: str, match_case: bool):
            if not query:
                return
            start = self.text.index(tk.INSERT)
            flags = "" if match_case else "-nocase"
            pos = self.text.search(query, start, stopindex=tk.END, nocase=not match_case)
            if not pos:
                # Wrap search from beginning
                pos = self.text.search(query, "1.0", stopindex=start, nocase=not match_case)
            if pos:
                end = f"{pos}+{len(query)}c"
                self.text.tag_remove("sel", "1.0", tk.END)
                self.text.tag_add("sel", pos, end)
                self.text.mark_set(tk.INSERT, end)
                self.text.see(pos)
                self._last_find = (query, match_case)

        FindDialog(self, do_find)

    # ----- Helpers ---------------------------------------------------------------------
    def _maybe_discard(self) -> bool:
        # If text content differs from disk state, ask.
        # We heurstically check via the StatusBar modified label or undo stack.
        if self.text.edit_modified():
            return confirm_discard_changes()
        return True

    def _open_path(self, path: Path):
        try:
            content = read_text_file(path)
        except Exception as exc:  # noqa: BLE001
            from tkinter import messagebox

            messagebox.showerror("Open failed", f"Could not open file:\n{exc}")
            return
        self.text.delete("1.0", tk.END)
        self.text.insert("1.0", content)
        self.current_path = Path(path)
        self.status.set_file(self.current_path)
        self.status.mark_saved()
        self.text.edit_modified(False)

    def _bind_shortcuts(self):
        b = self.master.bind
        b("<Control-n>", lambda e: (self.action_new(), "break"))
        b("<Control-o>", lambda e: (self.action_open(), "break"))
        b("<Control-s>", lambda e: (self.action_save(), "break"))
        b("<Control-S>", lambda e: (self.action_save_as(), "break"))  # Ctrl+Shift+S
        b("<Alt-F4>", lambda e: (self.action_exit(), "break"))
        b("<Control-f>", lambda e: (self.action_find(), "break"))
        b("<Control-a>", lambda e: (select_all(self.text), "break"))
        b("<F5>", lambda e: (insert_time_date(self.text), "break"))
        b("<Delete>", lambda e: (delete_selection_or_char(self.text), "break"))
