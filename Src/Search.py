from sklearn.metrics.pairwise import cosine_similarity
from Src.Preprocessing import preprocess_text

def SearchQuery(query, tfidf_matrix, vectorizer, paths, top_k = 5):
    
    #Preprocess the Users Query
    QueryTokens = preprocess_text(query)

    #Convert token list into string
    QueryText = " ".join(QueryTokens)

    #Convert the text into TF-IDF vector
    QueryVector = vectorizer.transform([QueryText])

    #Computes cosine similarity bw query and all docs
    Similarities = cosine_similarity(QueryVector, tfidf_matrix)[0]

    #Pairs each file path with its similarity score
    Results = list(zip(paths, Similarities))

    #sort in descending order
    Results.sort(key = lambda x: x[1], reverse=True)

    return Results[:top_k]#top k most relevant