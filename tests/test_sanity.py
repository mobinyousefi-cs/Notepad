#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Basic import & file I/O tests for the notepad package.
"""
from __future__ import annotations

from pathlib import Path

import pytest


def test_import_package():
    import notepad  # noqa: F401


@pytest.mark.parametrize("content", ["", "hello", "مرحبا", "line1\nline2\n"])
def test_file_ops_roundtrip(tmp_path: Path, content: str):
    from notepad.file_ops import write_text_file, read_text_file

    p = tmp_path / "sample.txt"
    write_text_file(p, content)
    assert p.exists()
    assert read_text_file(p) == content
