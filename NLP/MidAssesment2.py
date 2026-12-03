import sys
import unicodedata
from pathlib import Path

HASANTA = "্"
IGNORED = {"‌", "‍"} 

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "input.txt"
OUTPUT_FILE = BASE_DIR / "output.txt"


def clean(text):
    return unicodedata.normalize("NFC", text).strip()


def to_units(text):
    units = []
    prefix = ""
    for ch in clean(text):
        if ch in IGNORED or ch.isspace():
            continue
        if ch == HASANTA:
            prefix = HASANTA
        elif unicodedata.combining(ch) and units:
            units[-1] += ch
        else:
            units.append(prefix + ch)
            prefix = ""
    if prefix and units:
        units[-1] += prefix
    return units


def key(text):
    return "".join(to_units(text)).replace(HASANTA, "")


def resolve_buffer(v1, conjunct_buffer, v2, valid_onsets):
    units = to_units("".join(conjunct_buffer))
    onsets = {key(o) for o in valid_onsets}
    onsets.discard("")

    for i in range(len(units)):
        tail = units[i:]
        if "".join(tail).replace(HASANTA, "") in onsets:
            coda = "".join(units[:i])
            onset = tail[0].lstrip(HASANTA) + "".join(tail[1:])
            return v1 + coda + "-" + onset + v2
    return v1 + "".join(units) + "-" + v2


def read_input(path):
    if not path.exists():
        raise FileNotFoundError(f"input.txt not found at: {path}")
    with open(path, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()

    if len(lines) < 4:
        raise ValueError(
            "input.txt needs 4 lines: first vowel, middle consonants, "
            "second vowel, valid onsets (comma separated)."
        )

    v1 = clean(lines[0])
    conjunct_buffer = list(clean(lines[1]))
    v2 = clean(lines[2])
    valid_onsets = {clean(x) for x in lines[3].split(",") if clean(x)}

    return v1, conjunct_buffer, v2, valid_onsets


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