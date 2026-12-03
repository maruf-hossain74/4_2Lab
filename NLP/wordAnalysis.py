word = input("Enter a word: ")

print("\n========== WORD ANALYSIS ==========")

print("Word:", word)
print("Length:", len(word))
print("First Character:", word[0])
print("Last Character:", word[-1])

if len(word) >= 3:
    print("Prefix (first 3 characters):", word[:3])
    print("Suffix (last 3 characters):", word[-3:])

print("Contains only alphabets:", word.isalpha())

print("Characters:")
for ch in word:
    print(ch, end=" ")

print("\n\n========== WORD GENERATION ==========")

print("Enter word for word generation with prefix: ", end = "")
word = input()
prefixes = ["un", "re", "pre", "dis"]
suffixes = ["ing", "ed", "er", "ness"]

print("\nWords using Prefixes:")
for prefix in prefixes:
    print(prefix + word)

print("Enter word for word generation with prefix: ", end = "")
word = input()

print("\nWords using Suffixes:")
for suffix in suffixes:
    print(word + suffix)