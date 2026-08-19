from sklearn.feature_extraction.text import CountVectorizer

documents = ["I love Python","I love Java","I  love AI"]

tokenized_doc=[]
for doc in documents:
    tokens = doc.lower().split()
    tokenized_doc.append(tokens)

print("Tokenized docs")
print(tokenized_doc)

vocab=[]

for tokens in tokenized_doc:
    for token in tokens:
        if token not in vocab:
            vocab.append(token)

print("\nVocabulary")
print(vocab)

bow=[]
for tokens in tokenized_doc:
    vector =[]
    for word in vocab:
        count = tokens.count(word)
        vector.append(count)
    bow.append(vector)

print("\n Bag of Words")
for vec in bow:
    print(vec)
    
#Bag of Words using sklearn library

vectorizer = CountVectorizer()
sk_bow = vectorizer.fit_transform(documents)

print("\nCountVectorizer Vocabulary:")
print(vectorizer.get_feature_names_out())

print("\nCountVectorizer Matrix:")
print(sk_bow.toarray())