import sys
import unicodedata
from pathlib import Path

HASANTA = "\u09CD"          # ্
IGNORED = {"\u200c", "\u200d"}  # ZWNJ, ZWJ

# input.txt / output.txt are looked up next to this script, not in the
# folder the terminal happens to be in.
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "input.txt"
OUTPUT_FILE = BASE_DIR / "output.txt"


def clean(text):
    """Normalize Unicode and trim whitespace."""
    return unicodedata.normalize("NFC", text).strip()


def split_consonants(text):
    """
    Turn a consonant string into a list of single consonants,
    ignoring the hasanta (্) that joins them in a conjunct.
        'ন্ত্র' -> ['ন', 'ত', 'র']
    Combining marks such as the nukta (়) stay attached to their consonant.
    """
    units = []
    for ch in clean(text):
        if ch == HASANTA or ch in IGNORED or ch.isspace():
            continue
        if unicodedata.combining(ch) and units:
            units[-1] += ch
        else:
            units.append(ch)
    return units


def render(units):
    """Join consonants back into a conjunct: ['ত','র'] -> 'ত্র'."""
    return HASANTA.join(units)


def resolve_buffer(v1, conjunct_buffer, v2, valid_onsets):
    # Find the longest valid onset, splitting only between whole consonants
    for i in range(len(conjunct_buffer)):
        onset = tuple(conjunct_buffer[i:])
        if onset in valid_onsets:
            coda = conjunct_buffer[:i]
            return v1 + render(coda) + "-" + render(onset) + v2

    # No valid onset found: all consonants stay with the first syllable
    return v1 + render(conjunct_buffer) + "-" + v2


def read_input(path):
    if not path.exists():
        raise FileNotFoundError(f"input.txt not found at: {path}")

    # utf-8-sig also accepts files saved by Notepad with a BOM
    with open(path, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()

    if len(lines) < 4:
        raise ValueError(
            "input.txt needs 4 lines: first vowel, middle consonants, "
            "second vowel, valid onsets (comma separated)."
        )

    v1 = clean(lines[0])
    conjunct_buffer = split_consonants(lines[1])
    v2 = clean(lines[2])

    valid_onsets = set()
    for item in lines[3].split(","):
        units = split_consonants(item)
        if units:
            valid_onsets.add(tuple(units))

    return v1, conjunct_buffer, v2, valid_onsets


def main():
    try:
        v1, conjunct_buffer, v2, valid_onsets = read_input(INPUT_FILE)
        result = resolve_buffer(v1, conjunct_buffer, v2, valid_onsets)
        text = "বিভক্ত শব্দ: " + result + "\n"
        status = 0
    except (FileNotFoundError, ValueError) as err:
        text = "Error: " + str(err) + "\n"
        status = 1

    with open(OUTPUT_FILE, "w", encoding="utf-8-sig") as f:
        f.write(text)

    print(f"Done. Output written to: {OUTPUT_FILE}")
    sys.exit(status)


if __name__ == "__main__":
    main()