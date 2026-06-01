from Src.FileHandler import ScanFolder
from Src.Indexing import BuildIndex
from Src.Search import SearchQuery   
import matplotlib.pyplot as plt
import time

# 1. Scan files
folder = input("Enter folder path: ")
files = ScanFolder(folder)

# 2. Build index
tfidf_matrix, vectorizer, paths = BuildIndex(files)

print(f"\nIndex built for {len(paths)} files")

print("\nIndexed Files:")
for p in paths:
    print(p)

# 3. Add test queries HERE
search_queries = [
    "machine learning",
    "Binary Tree",
    "network security",
    "python",
    "code",
    "search",
    "project",
    "learning"
]

#Select Mode
INTERACTIVE_MODE = False

check = input("Do you want to search your own values?(yes/no) - ").lower().strip()

if check == "yes":
    INTERACTIVE_MODE = True
    print("Interactive mode turned on")
else:
    INTERACTIVE_MODE = False
    print("Interactive mode turned off")
queries = []

if INTERACTIVE_MODE:
    print("\n--- Enter Search Queries ---")
    while True:
        query = input("\nEnter search query ('exit' to end): ").strip()

        if query.lower() == "exit":
            break

        queries.append(query)

else:
    print("Entering pre set queries")
    queries = search_queries


#Print section
print("\n--- Evaluation Results ---")

for q in queries:
    start_time = time.time()
    print(f"\nQuery: {q}")
    print("-" * 60)
    print(f"{'Rank':<6}{'File Name':<30}{'Similarity Score'}")
    print("-" * 60)

    results = SearchQuery(q, tfidf_matrix, vectorizer, paths)
    results = [(p, s) for p, s in results if s > 0.0001] #Strictness 
    results = results[:5]

    if not results:
        print("No relevant documents found.")
        continue

    for i, (path, score) in enumerate(results, start=1):
        file_name = path.split("\\")[-1]

        if i == 1:
            print(f"{i:<6}{file_name:<30}{score:.4f}   <-- Best Match")
        else:
            print(f"{i:<6}{file_name:<30}{score:.4f}")
    
    end_time = time.time()
    print(f"\n Search completed in {end_time - start_time:.4f} seconds")


#D:\Major Project\Test\Projects