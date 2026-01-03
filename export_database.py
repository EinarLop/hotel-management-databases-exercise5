import sqlite3
DATABASE_NAME = 'hotel-management'

def export_to_sql():
    conn = sqlite3.connect(DATABASE_NAME)
    with open('backup.sql', 'w') as f:
        for line in conn.iterdump():
            f.write(f'{line}\n')
    conn.close()
    print(f"Database exported to backup.sql")

export_to_sql()