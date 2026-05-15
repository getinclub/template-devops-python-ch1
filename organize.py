from pathlib import Path


def organize_by_extension(source_dir: Path) -> None:
    """Move files in source_dir into subfolders named by extension."""
    raise NotImplementedError("Implement organize_by_extension() per README.md")


if __name__ == "__main__":
    import sys

    organize_by_extension(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("."))
