import nltk
from nltk.tokenize import word_tokenize

nltk.download("punkt_tab")

text= input()

tokens = word_tokenize(text)

print("Orginal Text")
print(text)

print("\nTokens")
print(tokens)

print("\nLength of Tokens")
print(len(tokens))
