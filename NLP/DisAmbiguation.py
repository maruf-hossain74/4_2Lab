import nltk
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.wsd import lesk
from nltk.tokenize import word_tokenize

samples = [
    ("I deposited money in the bank.", "bank"),
    ("We sat on the bank of the river.", "bank"),

    ("The bat flew out of the cave.", "bat"),
    ("He hit the ball with a bat.", "bat"),

    ("The bark of the tree is rough.", "bark"),
    ("The dog began to bark.", "bark"),

    ("He lit a match.", "match"),
    ("India won the cricket match.", "match"),

    ("Flowers bloom in spring.", "spring"),
    ("Water flows from the spring.", "spring")
]

print("========== WORD SENSE DISAMBIGUATION ==========\n")

for sentence, word in samples:
    tokens = word_tokenize(sentence)

    sense = lesk(tokens, word)

    print("Sentence:", sentence)
    print("Ambiguous Word:", word)

    if sense:
        print("Predicted Sense:", sense.name())
        print("Meaning:", sense.definition())
    else:
        print("No sense found.")

    print("-----------------------------------------------")