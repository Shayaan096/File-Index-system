import os
from collections import deque
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any

# --- Trie for Fast Keyword Search ---
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.file_metadata = [] # List of file records matching this name

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str, metadata: Any):
        node = self.root
        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
        node.file_metadata.append(metadata)

    def search(self, prefix: str) -> List[Any]:
        node = self.root
        for char in prefix.lower():
            if char not in node.children:
                return []
            node = node.children[char]
        
        # Collect all results under this prefix
        results = []
        self._collect_all(node, results)
        return results

    def _collect_all(self, node: TrieNode, results: List[Any]):
        if node.is_end_of_word:
            results.extend(node.file_metadata)
        for child in node.children.values():
            self._collect_all(child, results)

# --- Queue for Background/Structured Indexing ---
class IndexingQueue:
    def __init__(self):
        self.queue = deque()

    def push(self, folder_path: str):
        self.queue.append(folder_path)

    def pop(self) -> Optional[str]:
        return self.queue.popleft() if self.queue else None

    def is_empty(self) -> bool:
        return len(self.queue) == 0

# --- Tree for Directory Representation ---
@dataclass
class DirectoryNode:
    name: str
    path: str
    children: Dict[str, 'DirectoryNode'] = field(default_factory=dict)
    files: List[str] = field(default_factory=list)

class DirectoryTree:
    def __init__(self, root_name: str, root_path: str):
        self.root = DirectoryNode(root_name, root_path)

    def add_path(self, full_path: str):
        # Build tree structure from full path
        if not full_path.startswith(self.root.path):
            return
            
        relative_path = os.path.relpath(full_path, self.root.path)
        if relative_path == ".":
            return
            
        parts = relative_path.replace("\\", "/").split("/")
        current_node = self.root
        
        running_path = self.root.path
        for part in parts:
            running_path = os.path.join(running_path, part)
            if part not in current_node.children:
                current_node.children[part] = DirectoryNode(part, running_path)
            current_node = current_node.children[part]
