import os
from Src.Preprocessing import preprocess_text

def ScanFolder(FolderPath):

    # List to store processed data for each file
    FileData = []

    # Walk through the directory tree starting from the given folder path
    for root, _, files in os.walk(FolderPath):
        for file in files:

            # Process only text files
            if file.lower().endswith(".txt"):
                FilePath = os.path.join(root, file)

                try:
                    # Open and read the content of the text file
                    with open(FilePath, "r", encoding="utf-8", errors="ignore") as f:
                        text = f.read()

                        # Preprocess the file content to extract meaningful tokens
                        tokens = preprocess_text(text)

                    # Store the file path and its corresponding tokens
                    FileData.append({
                        "path": FilePath,
                        "tokens": tokens
                    })

                # Handle file read errors gracefully
                except Exception as e:
                    print(f"Error reading {FilePath}: {e}")

    # Return the processed data for all scanned files
    return FileData
