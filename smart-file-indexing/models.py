from dataclasses import dataclass, asdict
from datetime import datetime

@dataclass
class FileModel:
    name: str
    path: str
    size: int
    extension: str
    last_modified: float
    file_id: int = None

    def to_dict(self):
        return asdict(self)

    @property
    def formatted_size(self):
        for unit in ['B', 'KB', 'MB', 'GB']:
            if self.size < 1024:
                return f"{self.size:.2f} {unit}"
            self.size /= 1024
        return f"{self.size:.2f} TB"

@dataclass
class DirectoryModel:
    path: str
    is_indexed: bool = False
