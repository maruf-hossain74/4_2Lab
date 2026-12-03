# POS Tag Ambiguity Resolution using Transition and Emission Probabilities (HMM + Viterbi)
from collections import defaultdict, Counter
import math

# ---------- 1. Tagged training corpus ("book" is ambiguous: NN and VB) ----------
train = [
    [("I", "PRP"), ("book", "VBP"), ("a", "DT"), ("room", "NN")],
    [("They", "PRP"), ("book", "VBP"), ("the", "DT"), ("ticket", "NN")],
    [("She", "PRP"), ("reads", "VBZ"), ("a", "DT"), ("book", "NN")],
    [("The", "DT"), ("book", "NN"), ("is", "VBZ"), ("good", "JJ")],
    [("The", "DT"), ("student", "NN"), ("reads", "VBZ"), ("the", "DT"), ("book", "NN")],
    [("A", "DT"), ("good", "JJ"), ("book", "NN"), ("is", "VBZ"), ("ready", "JJ")],
    [("He", "PRP"), ("reads", "VBZ"), ("a", "DT"), ("report", "NN")],
    [("We", "PRP"), ("submit", "VBP"), ("the", "DT"), ("report", "NN")],
]

# ---------- 2. Count transitions and emissions ----------
trans_c = defaultdict(Counter)   # C(prev_tag, tag)
emit_c = defaultdict(Counter)    # C(tag, word)
tags = set()
for sent in train:
    prev = "<s>"
    for word, tag in sent:
        trans_c[prev][tag] += 1
        emit_c[tag][word.lower()] += 1
        tags.add(tag)
        prev = tag
    trans_c[prev]["</s>"] += 1
tags = sorted(tags)

# ---------- 3. Probabilities with add-one (Laplace) smoothing ----------
vocab = {w for t in emit_c for w in emit_c[t]}
V, T = len(vocab) + 1, len(tags) + 1       # +1 for unknown word / </s>

def trans_p(prev, tag):
    c = trans_c[prev]
    return (c[tag] + 1) / (sum(c.values()) + T)

def emit_p(tag, word):
    c = emit_c[tag]
    return (c[word.lower()] + 1) / (sum(c.values()) + V)

print("Transition probabilities P(tag | previous tag):")
for prev in ["<s>"] + tags:
    row = {t: round(trans_p(prev, t), 3) for t in tags if trans_c[prev][t] > 0}
    print(f"  P(. | {prev:<4}) = {row}")

print("\nEmission probabilities for the ambiguous word 'book':")
for t in tags:
    if emit_c[t]["book"] > 0:
        print(f"  P(book | {t}) = {emit_p(t, 'book'):.4f}")

# ---------- 4. Viterbi algorithm ----------
def viterbi(words):
    n = len(words)
    score = [{} for _ in range(n)]
    back = [{} for _ in range(n)]
    for t in tags:
        score[0][t] = math.log(trans_p("<s>", t)) + math.log(emit_p(t, words[0]))
        back[0][t] = None
    for i in range(1, n):
        for t in tags:
            best_prev = max(tags, key=lambda p: score[i-1][p] + math.log(trans_p(p, t)))
            score[i][t] = (score[i-1][best_prev] + math.log(trans_p(best_prev, t))
                           + math.log(emit_p(t, words[i])))
            back[i][t] = best_prev
    last = max(tags, key=lambda t: score[-1][t] + math.log(trans_p(t, "</s>")))
    path = [last]
    for i in range(n - 1, 0, -1):
        path.append(back[i][path[-1]])
    path.reverse()
    return list(zip(words, path))

# ---------- 5. Resolve the ambiguity of 'book' in different contexts ----------
tests = [
    ["I", "book", "a", "room"],          # book = verb
    ["She", "reads", "a", "book"],       # book = noun
    ["The", "book", "is", "good"],       # book = noun
    ["They", "book", "the", "report"],   # book = verb
]
print("\nTagged test sentences:")
for s in tests:
    print(" ", " ".join(f"{w}/{t}" for w, t in viterbi(s)))