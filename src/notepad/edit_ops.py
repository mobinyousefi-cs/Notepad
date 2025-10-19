#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=
Project: Python Notepad (Tkinter)
File: edit_ops.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================
"""
from __future__ import annotations

from datetime import datetime
import tkinter as tk

from .constants import DATE_TIME_FORMAT


def insert_time_date(widget: tk.Text) -> None:
    widget.insert(tk.INSERT, datetime.now().strftime(DATE_TIME_FORMAT))


def delete_selection_or_char(widget: tk.Text) -> None:
    try:
        widget.delete(tk.SEL_FIRST, tk.SEL_LAST)
    except tk.TclError:
        widget.delete(tk.INSERT)


def select_all(widget: tk.Text) -> None:
    widget.tag_add(tk.SEL, "1.0", tk.END)
    widget.mark_set(tk.INSERT, "1.0")
    widget.see(tk.INSERT)
