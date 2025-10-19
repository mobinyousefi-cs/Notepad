#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=
Project: Python Notepad (Tkinter)
File: main.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================
"""
from __future__ import annotations

import argparse
from pathlib import Path
import tkinter as tk
from tkinter import ttk

from .app import NotepadApp
from .constants import APP_NAME


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="notepad", description=f"{APP_NAME} — Tkinter Notepad")
    parser.add_argument("--file", type=str, help="Open a file at startup", default=None)
    args = parser.parse_args(argv)

    root = tk.Tk()
    # Use ttk theme for cleaner look
    try:
        style = ttk.Style(root)
        if "clam" in style.theme_names():
            style.theme_use("clam")
    except Exception:
        pass

    start_path = Path(args.file) if args.file else None
    NotepadApp(root, start_file=start_path)

    root.geometry("900x600")
    root.minsize(480, 320)
    root.mainloop()
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
