from database import get_all_files
from datetime import datetime
from indexer import get_trie

def search_file(keyword):
    # Try searching in the Trie first (In-memory, specified in proposal)
    trie = get_trie()
    results = trie.search(keyword)
    
    # If Trie is empty (e.g., first run or no indexing yet), check DB
    if not results:
        results = get_all_files(keyword)
    
    if results:
        print(f"\nFound {len(results)} matches:")
        print("-" * 50)
        for r in results:
            mod_time = datetime.fromtimestamp(r.last_modified).strftime('%Y-%m-%d %H:%M:%S')
            print(f"Name: {r.name}")
            print(f"Path: {r.path}")
            print(f"Size: {r.formatted_size}")
            print(f"Last Modified: {mod_time}")
            print("-" * 50)
    else:
        print("No files found.")
