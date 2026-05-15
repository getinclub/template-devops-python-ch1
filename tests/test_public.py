from pathlib import Path
import tempfile

import pytest

import organize


def test_organize_moves_txt_files():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "a.txt").write_text("hi")
        (root / "b.pdf").write_bytes(b"%PDF")
        organize.organize_by_extension(root)
        assert (root / "txt" / "a.txt").is_file()
        assert (root / "pdf" / "b.pdf").is_file()
