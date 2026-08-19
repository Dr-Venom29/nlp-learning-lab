import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tag import pos_tag
from nltk.corpus import wordnet
from nltk.tokenize import word_tokenize

nltk.download("wordnet")
nltk.download("punkt_tab")
nltk.download("averaged_perceptron_tagger_eng")

text = input()
tokens = word_tokenize(text)

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

print("Stemming:")
for word in tokens:
    print(f"{word} -> {stemmer.stem(word)}")

tagged_words = pos_tag(tokens)
print("pos tags")
print(tagged_words)

def pos_tagger(tag):
    if tag.startswith("J"):
        return wordnet.ADJ
    
    elif tag.startswith("N"):
        return wordnet.NOUN
    
    elif tag.startswith("R"):
        return wordnet.ADV
    
    elif tag.startswith("V"):
        return wordnet.VERB
            
    else:
        return None

print("\nLemmatization:")
for word,tag in tagged_words:
    wordnet_pos = pos_tagger(tag)
    if wordnet_pos:
        lemma = lemmatizer.lemmatize(word,pos=wordnet_pos)
    else:
        lemma =word
    print(f"{word} ({tag})->{lemma}")