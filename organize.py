from pathlib import Path


def organize_by_extension(source_dir: Path) -> None:
    """Organize files in source_dir into subfolders by extension."""
    # TODO: implement per README
    return


if __name__ == "__main__":
    import sys

    organize_by_extension(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("."))
