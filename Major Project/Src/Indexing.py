from sklearn.feature_extraction.text import TfidfVectorizer

# Builds a TF-IDF based semantic index from the preprocessed file data
def BuildIndex(FileData):
    documents = []
    paths = []

    
    for item in FileData:
        documents.append(" ".join(item["tokens"]))#converts the token list back into a single string to be vectorized
        paths.append(item["path"])# Stores the file path to maintain mapping with TF-IDF vectors

    vectorizer = TfidfVectorizer() # Initializes the TF-IDF vectorizer
    tfidf_matrix = vectorizer.fit_transform(documents)# Learns vocabulary and transforms documents into TF-IDF vectors

    return tfidf_matrix, vectorizer, paths