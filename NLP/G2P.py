# Grapheme-to-Phoneme (G2P) Conversion: CMU Pronouncing Dictionary + rule-based fallback
# Install once:  pip install nltk        (CMUdict is downloaded below)
#           or:  pip install cmudict     (used automatically if NLTK data is unavailable)

# ---------- 1. Load the pronunciation dictionary ----------
try:
    import nltk
    nltk.download("cmudict", quiet=True)
    from nltk.corpus import cmudict
    cmu = cmudict.dict()
except Exception:
    import cmudict
    cmu = cmudict.dict()
print("Dictionary loaded:", len(cmu), "words\n")

# ---------- 2. Rule-based G2P for out-of-vocabulary (OOV) words ----------
# Multi-letter graphemes are matched first (longest match), then single letters.
RULES = [
    ("tch", ["CH"]), ("sh", ["SH"]), ("ch", ["CH"]), ("th", ["TH"]),
    ("ph", ["F"]), ("ng", ["NG"]), ("ck", ["K"]), ("qu", ["K", "W"]),
    ("ee", ["IY"]), ("oo", ["UW"]), ("ea", ["IY"]), ("ai", ["EY"]),
    ("oa", ["OW"]), ("ou", ["AW"]), ("ow", ["OW"]),
    ("a", ["AE"]), ("e", ["EH"]), ("i", ["IH"]), ("o", ["AA"]), ("u", ["AH"]),
    ("b", ["B"]), ("c", ["K"]), ("d", ["D"]), ("f", ["F"]), ("g", ["G"]),
    ("h", ["HH"]), ("j", ["JH"]), ("k", ["K"]), ("l", ["L"]), ("m", ["M"]),
    ("n", ["N"]), ("p", ["P"]), ("r", ["R"]), ("s", ["S"]), ("t", ["T"]),
    ("v", ["V"]), ("w", ["W"]), ("x", ["K", "S"]), ("y", ["Y"]), ("z", ["Z"]),
]

def rule_g2p(word):
    word, i, out = word.lower(), 0, []
    while i < len(word):
        for graph, phones in RULES:
            if word.startswith(graph, i):
                out += phones
                i += len(graph)
                break
        else:                      # unknown character: skip it
            i += 1
    return out

def g2p(word):
    """Return (phonemes, source). Dictionary first, rules for OOV words."""
    w = word.lower()
    if w in cmu:
        return cmu[w][0], "CMUdict"
    return rule_g2p(w), "rules"

# ---------- 3. ARPAbet -> IPA ----------
ARPA2IPA = {
    "AA": "ɑ", "AE": "æ", "AH": "ʌ", "AO": "ɔ", "AW": "aʊ", "AY": "aɪ",
    "EH": "ɛ", "ER": "ɝ", "EY": "eɪ", "IH": "ɪ", "IY": "i", "OW": "oʊ",
    "OY": "ɔɪ", "UH": "ʊ", "UW": "u", "B": "b", "CH": "tʃ", "D": "d",
    "DH": "ð", "F": "f", "G": "ɡ", "HH": "h", "JH": "dʒ", "K": "k",
    "L": "l", "M": "m", "N": "n", "NG": "ŋ", "P": "p", "R": "ɹ",
    "S": "s", "SH": "ʃ", "T": "t", "TH": "θ", "V": "v", "W": "w",
    "Y": "j", "Z": "z", "ZH": "ʒ",
}

def to_ipa(phones):
    return "".join(ARPA2IPA.get(p.rstrip("012"), p.lower()) for p in phones)

# ---------- 4. Run on sample words ----------
words = ["hello", "world", "through", "tough", "computer", "data",
         "kolkata", "jkkniu", "blorf"]
print(f"{'Word':<10}{'Source':<9}{'ARPAbet':<34}IPA")
print("-" * 70)
for w in words:
    ph, src = g2p(w)
    print(f"{w:<10}{src:<9}{' '.join(ph):<34}/{to_ipa(ph)}/")

# ---------- 5. Convert a whole sentence ----------
sentence = "natural language processing is fun"
print("\nSentence:", sentence)
for w in sentence.split():
    print(f"  {w:<12}-> {' '.join(g2p(w)[0])}")