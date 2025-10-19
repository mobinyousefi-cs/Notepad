#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=
Project: Python Notepad (Tkinter)
File: file_ops.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================
"""
from __future__ import annotations

from pathlib import Path
from tkinter import filedialog
from tkinter import messagebox

from .constants import DEFAULT_FILE_NAME


def read_text_file(path: Path) -> str:
    """Read UTF‑8 text from *path*. Raises on failure."""
    return Path(path).read_text(encoding="utf-8")


def write_text_file(path: Path, content: str) -> None:
    """Write UTF‑8 text to *path*. Creates parent dirs when needed."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


# ----- Tkinter helpers (UI coupled) -----------------------------------------------------

def ask_open_path(initial: Path | None = None) -> Path | None:
    filename = filedialog.askopenfilename(
        initialdir=str(initial or Path.cwd()),
        title="Open",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
    )
    return Path(filename) if filename else None


def ask_save_path(default_name: str = DEFAULT_FILE_NAME, initial: Path | None = None) -> Path | None:
    filename = filedialog.asksaveasfilename(
        initialdir=str(initial or Path.cwd()),
        title="Save As",
        defaultextension=".txt",
        initialfile=default_name,
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
    )
    return Path(filename) if filename else None


def confirm_discard_changes() -> bool:
    return messagebox.askyesno("Unsaved changes", "Discard unsaved changes?")
