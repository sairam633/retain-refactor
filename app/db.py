import sqlite3

conn = None
cursor = None

def init_db():
    global conn, cursor
    conn = sqlite3.connect('users.db', check_same_thread=False)
    cursor = conn.cursor()

def get_db():
    return conn, cursor
