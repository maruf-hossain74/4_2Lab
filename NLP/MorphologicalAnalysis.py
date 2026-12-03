
# Python Program for:
# a) Morphological Analysis 
# b) N-Gram Generation 
# c) N-Gram Smoothing 

import nltk

# Download required NLTK resources
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')

from nltk.tokenize import word_tokenize
from nltk import pos_tag
from nltk.util import ngrams
from nltk.lm import MLE, Laplace
from nltk.lm.preprocessing import padded_everygram_pipeline

# ------------------------------------------------
# INPUT TEXT
# ------------------------------------------------

text = "The students are studying natural language processing."


# ------------------------------------------------
# a) MORPHOLOGICAL ANALYSIS
# ------------------------------------------------

print("========== MORPHOLOGICAL ANALYSIS ==========")

words = word_tokenize(text)
tagged_words = pos_tag(words)

for word, tag in tagged_words:
    print("Word:", word)
    print("POS :", tag)
    print("Length:", len(word))
    print("----------------------------")


# ------------------------------------------------
# b) GENERATE N-GRAMS
# ------------------------------------------------

print("\n========== N-GRAM GENERATION ==========")

tokens = word_tokenize(text.lower())

# Bigram
print("\nBigrams:")
bigrams = list(ngrams(tokens, 2))

for gram in bigrams:
    print(gram)

# Trigram
print("\nTrigrams:")
trigrams = list(ngrams(tokens, 3))

for gram in trigrams:
    print(gram)


# ------------------------------------------------
# c) N-GRAM SMOOTHING
# ------------------------------------------------

print("\n========== N-GRAM SMOOTHING ==========")

# Prepare training data for a bigram model
train_data, padded_sents = padded_everygram_pipeline(2, [tokens])

# MLE Model
model_mle = MLE(2)
model_mle.fit(train_data, padded_sents)

print("\nMLE Probability:")
print("P('language' | 'natural') =",
      model_mle.score("language", ["natural"]))


# Laplace Smoothing Model
train_data2, padded_sents2 = padded_everygram_pipeline(2, [tokens])

model_laplace = Laplace(2)
model_laplace.fit(train_data2, padded_sents2)

print("\nLaplace Smoothing Probability:")
print("P('language' | 'natural') =",
      model_laplace.score("language", ["natural"]))

# Test an unseen bigram
print("\nProbability of unseen bigram:")
print("P('students' | 'language') =",
      model_laplace.score("students", ["language"]))
