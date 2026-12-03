## 5. POS Tagging and Finding POS of a Given Word

### Python Program

# ```python
# Python Program for POS Tagging

import nltk
from nltk.tokenize import word_tokenize

# Download required resources
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')

# Sample list of 10 words
words = [
    "The", "student", "reads", "a", "book",
    "quickly", "in", "the", "library", "today"
]

# POS Tagging
tagged_words = nltk.pos_tag(words)

print("========== POS TAGGING ==========")

for word, tag in tagged_words:
    print(word, "->", tag)

# Find POS for any given word
search_word = input("\nEnter a word to find its POS: ")

found = False

for word, tag in tagged_words:
    if word.lower() == search_word.lower():
        print("POS of", search_word, "is:", tag)
        found = True
        break

if not found:
    print("Word not found in the sample list.")
# ```

# ### Sample Output

# ```text
# ========== POS TAGGING ==========

# The -> DT
# student -> NN
# reads -> VBZ
# a -> DT
# book -> NN
# quickly -> RB
# in -> IN
# the -> DT
# library -> NN
# today -> NN

# Enter a word to find its POS: student

# POS of student is: NN
# ```

# ### Common POS Tags

# | Tag     | Meaning                   |
# | ------- | ------------------------- |
# | **NN**  | Noun                      |
# | **VB**  | Verb                      |
# | **VBZ** | Verb, 3rd person singular |
# | **JJ**  | Adjective                 |
# | **RB**  | Adverb                    |
# | **DT**  | Determiner                |
# | **IN**  | Preposition               |
# | **PRP** | Personal Pronoun          |

# ### Conclusion

# **POS (Part-of-Speech) tagging** assigns a grammatical category to each word in a sentence. The NLTK `pos_tag()` function is used to identify the POS of the sample words.
