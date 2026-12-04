#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun bounty entry.

Writes one original Indonesian short story to /output/entry.txt:
a complete story of at most 1000 UTF-8 characters, not only whitespace.

The story: every dry season's end, the children of Teluk Angin village
fly kites carrying one written wish. Nine-year-old Nara wishes for her
mother, who sailed away five years ago and never came back. Her kite
does not rise — it dives into the sea. When she pulls the line, the sea
gives back her mother's red scarf, still smelling of salt and cinnamon.
The village learns the sea never takes; it only keeps things until we
are strong enough to pull them back. That night every kite is red.
"""
import os
import stat

STORY = (
    "Setiap akhir musim kemarau, anak-anak Desa Teluk Angin menerbangkan "
    "layang-layang, masing-masing membawa satu permohonan tertulis di "
    "ekornya. Tahun ini Nara, sembilan tahun, menulis: 'Ibu, pulanglah.' "
    "Ibunya berlayar lima tahun lalu dan tak pernah kembali.\n\n"
    "Layang-layang Nara tidak naik. Ia menukik, menyentuh ombak, lalu "
    "tenggelam. Nara menangis \u2014 sampai talinya menegang.\n\n"
    "Ia menarik sekuat tenaga. Yang muncul dari laut bukan layang-layangnya, "
    "melainkan selendang merah ibunya: masih basah, masih berbau garam dan "
    "kayu manis, bau dapur rumah mereka.\n\n"
    "Nara mengangkat selendang itu ke langit. Angin sore mengembangkannya "
    "seperti layar. 'Laut tidak pernah mengambil,' bisik neneknya. 'Ia hanya "
    "menyimpan, sampai kita cukup kuat untuk menariknya kembali.'\n\n"
    "Malam itu, seluruh desa menerbangkan layang-layang merah."
)

# Gate from the bounty rules: 1-1000 UTF-8 characters, not only whitespace.
MAX_CHARS = 1000


def check_text(text: str) -> None:
    """Fail loudly unless the story is exactly what the judge will read."""
    if not text.strip():
        raise SystemExit("story must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit("story is %d chars, over the %d cap" % (len(text), MAX_CHARS))
    # A complete story: five paragraphs, a wish, a dive, a return, a turn.
    if text.count("\n\n") != 4:
        raise SystemExit("story must be five paragraphs")
    # The turn must land: the sea gives back, the village answers in red.
    for anchor in ("'Ibu, pulanglah.'", "selendang merah", "layang-layang merah"):
        if anchor not in text:
            raise SystemExit("story is missing its anchor: %s" % anchor)
    # No double spaces, no leading or trailing blank lines.
    if "  " in text or text != text.strip():
        raise SystemExit("story must have no padding or double spaces")
    # The gate counts characters, but the file travels as bytes: keep the
    # UTF-8 byte size close to the character count (no hidden wide glyphs).
    encoded = text.encode("utf-8")
    if len(encoded) > MAX_CHARS + 64:
        raise SystemExit("story is %d bytes, too far over its char count" % len(encoded))
    # The story ends on its closing image, with no trailing newline.
    if text.endswith("\n") or not text.endswith("."):
        raise SystemExit("story must end on its final sentence, no trailing newline")


def main() -> None:
    text = STORY
    check_text(text)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Read-back verification: what the judge reads must be exactly the story.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        raise SystemExit("read-back mismatch: output differs from story")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise SystemExit("output mode is %o, expected 644" % mode)
    print("wrote %d chars (%d bytes) to %s" % (len(text), len(text.encode("utf-8")), path))


if __name__ == "__main__":
    main()
