import os
from database import save_file_metadata
from models import FileModel
from data_structures import IndexingQueue, Trie, DirectoryTree

# Global stores
file_trie = Trie()
directory_tree = None

def scan_directory(path):
    global directory_tree
    if not os.path.exists(path):
        print(f"Error: Path '{path}' does not exist.")
        return

    print(f"Scanning: {path}")
    count = 0
    
    # Initialize Tree structure
    directory_tree = DirectoryTree(os.path.basename(path) or path, path)
    
    # Using Queue for BFS traversal as specified in the proposal
    scanner_queue = IndexingQueue()
    scanner_queue.push(path)

    while not scanner_queue.is_empty():
        current_dir = scanner_queue.pop()
        
        # Add to Tree
        directory_tree.add_path(current_dir)
        
        try:
            with os.scandir(current_dir) as it:
                for entry in it:
                    if entry.is_dir(follow_symlinks=False):
                        scanner_queue.push(entry.path)
                    elif entry.is_file():
                        try:
                            stats = entry.stat()
                            _, extension = os.path.splitext(entry.name)
                            
                            file_model = FileModel(
                                name=entry.name,
                                path=entry.path,
                                size=stats.st_size,
                                extension=extension,
                                last_modified=stats.st_mtime
                            )
                            
                            # 1. Save to Database (Persistence)
                            save_file_metadata(file_model)
                            
                            # 2. Add to Trie (Fast In-Memory Search)
                            file_trie.insert(entry.name, file_model)
                            
                            count += 1
                        except OSError as e:
                            print(f"Error accessing file {entry.name}: {e}")
        except OSError as e:
            print(f"Error scanning directory {current_dir}: {e}")

    print(f"Indexing complete! {count} files indexed and added to Trie/Tree.")

def get_trie():
    return file_trie

def get_tree():
    return directory_tree
