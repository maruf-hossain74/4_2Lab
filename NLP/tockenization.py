import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

text = "JKKNIU stands as a dedicated center for higher education, honoring the profound cultural and literary legacy of Bangladesh's national poet."

tokens = word_tokenize(text)

print("Original Text:")
print(text)

print("\nTokens:")
print(tokens)

stop_words = set(stopwords.words('english'))

filtered_tokens = [ word for word in tokens if word.lower() not in stop_words and word.isalpha()]

print("\nAfter Stop Word Removal:")
print(filtered_tokens)