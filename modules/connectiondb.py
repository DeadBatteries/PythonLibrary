import sqlite3 

def connect_db():

    conn = sqlite3.connect("database/database.db")
    return conn

