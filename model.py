import sqlite3

class PhishModel:
    def __init__(self, db_path="data/phishing_urls.db"):
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.setup_table()

    def setup_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS checked_urls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                result TEXT NOT NULL,
                checked_at TEXT NOT NULL
            )
        ''')
        self.conn.commit()

    def insert_record(self, url, result, checked_at):
        self.cursor.execute(
            "INSERT INTO checked_urls (url, result, checked_at) VALUES (?, ?, ?)",
            (url, result, checked_at)
        )
        self.conn.commit()

    def get_all_records(self):
        self.cursor.execute("SELECT * FROM checked_urls ORDER BY checked_at DESC")
        return self.cursor.fetchall()

    def search_url(self, url):
        self.cursor.execute("SELECT * FROM checked_urls WHERE url LIKE ?", ('%' + url + '%',))
        return self.cursor.fetchall()

    def delete_record(self, record_id):
        self.cursor.execute("DELETE FROM checked_urls WHERE id = ?", (record_id,))
        self.conn.commit()

    def delete_all(self):
        self.cursor.execute("DELETE FROM checked_urls")
        self.conn.commit()

    def get_phishing_only(self):
        self.cursor.execute("SELECT * FROM checked_urls WHERE result = 'Phishing'")
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()
