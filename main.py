import os
from pathlib import Path


def entry_line():
    dish = "Nasi goreng kampung"
    trick = (
        "sangrai terasi sampai wanginya naik, lalu siram kecap di pinggir "
        "wajan panas biar karamelnya nempel, rasanya langsung pulang ke dapur ibu."
    )
    return f"{dish}: {trick}"


def main():
    out = Path("/output/entry.txt")
    os.makedirs(out.parent, exist_ok=True)
    out.write_text(entry_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
