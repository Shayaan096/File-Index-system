# 🔍 Smart File Indexing

A robust CLI tool to scan local directories, index file metadata into a SQLite database, and perform fast keyword searches.

## 🚀 Features
- **Fast Indexing**: Uses `os.walk` and background SQLite indexing.
- **Rich Metadata**: Stores file name, full path, size, extension, and last modification date.
- **Easy Search**: Keyword-based search with formatted results.
- **Data Models**: Clean separation of concerns using Python data classes.

## 📁 System Architecture
```text
+----------------+       +------------------+       +------------------+
|    main.py     | <---> |    indexer.py    | ----> |   database.py    |
|  (CLI Portal)  |       | (File Scanner)   |       | (SQLite Logic)   |
+----------------+       +------------------+       +------------------+
       ^                          |                          |
       |                          v                          v
       |                 +------------------+       +------------------+
       +---------------> |    search.py     | <---- |    index.db      |
                         | (Keyword Query)  |       | (File Metadata)  |
                         +------------------+       +------------------+
```

## 🛠️ Folder Structure
- `main.py`: Entry point for the application.
- `indexer.py`: Logic for scanning directories recursively.
- `search.py`: Logic for querying the index database.
- `database.py`: SQLite interaction and table management.
- `models.py`: Data classes representing the application's domain objects.
- `index.db`: The local database storing all indexed metadata.

## ⚙️ How to Run
1. Ensure you have **Python 3.10+** installed.
2. Open your terminal in the project folder.
3. Run the following command:
   ```bash
   python main.py
   ```
