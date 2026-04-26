from database import get_connection

conn=get_connection()
cursor=conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT
               )
''')


# job table 
cursor.execute('''
CREATE TABLE IF NOT EXISTS jobs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        company TEXT,
        location TEXT,
        description TEXT  
          )
''')


# Applicatin table
cursor.execute('''
CREATE TABLE IF NOT EXISTS applications(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        job_id INTEGER
               )

''')

conn.commit()
conn.close()

print("Database ready")