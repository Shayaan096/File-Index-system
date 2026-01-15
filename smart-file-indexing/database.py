import sqlite3
from models import FileModel

def connect_db():
    conn = sqlite3.connect("index.db")
    return conn

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()
    # For development/initial setup: ensure schema matches current model
    # Note: In production, you'd use migrations.
    cursor.execute("DROP TABLE IF EXISTS files")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS files (
            file_id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_name TEXT,
            file_path TEXT,
            file_size INTEGER,
            extension TEXT,
            last_modified REAL
        )
    """)
    # Add an index for faster searching
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_file_name ON files(file_name)")
    conn.commit()
    conn.close()

def save_file_metadata(file_model: FileModel):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO files (file_name, file_path, file_size, extension, last_modified)
        VALUES (?, ?, ?, ?, ?)
    """, (file_model.name, file_model.path, file_model.size, file_model.extension, file_model.last_modified))
    conn.commit()
    conn.close()

def get_all_files(keyword):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT file_name, file_path, file_size, extension, last_modified 
        FROM files 
        WHERE file_name LIKE ?
    """, ('%' + keyword + '%',))
    rows = cursor.fetchall()
    conn.close()
    return [FileModel(name=r[0], path=r[1], size=r[2], extension=r[3], last_modified=r[4]) for r in rows]

create_tables()
