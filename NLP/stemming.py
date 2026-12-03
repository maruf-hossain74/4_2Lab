# ## 4. Install NLTK Toolkit and Perform Stemming

# ### Step 1: Install NLTK

# Open Command Prompt/Terminal and run:

# ```bash
# pip install nltk
# ```

# ### Step 2: Python Program

# ```python
# # Python Program to Perform Stemming using NLTK

import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

# Download tokenizer
nltk.download('punkt')
nltk.download('punkt_tab')

# Create Porter Stemmer object
stemmer = PorterStemmer()

# Input text
text = "The students are studying and playing games. They studied yesterday."

# Tokenization
words = word_tokenize(text)

# Perform stemming
print("Original Words:")
print(words)

print("\nStemmed Words:")
for word in words:
    print(word, "->", stemmer.stem(word))
# ```

# ### Sample Output

# ```text
# Original Words:
# ['The', 'students', 'are', 'studying', 'and', 'playing', 'games', '.', 'They', 'studied', 'yesterday', '.']

# Stemmed Words:
# The -> the
# students -> student
# are -> are
# studying -> studi
# and -> and
# playing -> play
# games -> game
# . -> .
# They -> they
# studied -> studi
# yesterday -> yesterday
# . -> .
# ```

# ### Short Explanation

# **Stemming** is the process of reducing words to their root/base form.

# Examples:

# ```text
# playing  → play
# played   → play
# students → student
# games    → game
# studied  → studi
# ```

# Here, **PorterStemmer** from the NLTK toolkit is used for stemming.
