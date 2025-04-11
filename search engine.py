import os
import re

def index_documents(directory):
    index = {}
    for filename in os.listdir(directory):
        if filename.endswith(".txt"):
            filepath = os.path.join(directory, filename)
            with open(filepath, 'r', encoding='utf-8') as file:
                for line_num, line in enumerate(file, start=1):
                    words = re.findall(r'\b\w+\b', line.lower())
                    for word in words:
                        if word not in index:
                            index[word] = []
                        index[word].append((filename, line_num, line.strip()))
    return index

def search(index, query):
    query = query.lower()
    if query in index:
        return index[query]
    else:
        return []

def main():
    folder = "documents"
    
    if not os.path.exists(folder):
        print("The 'documents' folder is missing. Please create it and add .txt files.")
        return
    
    print("Building index...")
    index = index_documents(folder)
    print("Index built. You can now search!")

    while True:
        user_input = input("\nEnter a word to search (or type 'exit' to quit): ").strip()
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
        results = search(index, user_input)
        if results:
            print(f"\nFound {len(results)} result(s):")
            for filename, line_num, line in results:
                print(f"{filename} (Line {line_num}): {line}")
        else:
            print("No results found.")

if __name__ == "__main__":
    main()
