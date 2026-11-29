CREATE TABLE messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    message_type TEXT NOT NULL,
    text_fi TEXT,
    text_en TEXT,
    created_at INTEGER NOT NULL UNIQUE
)