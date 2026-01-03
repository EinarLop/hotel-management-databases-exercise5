import json
import sqlite3
import time
import random

CREATE_DATABASE_SCRIPT = 'create_database.sql'
CREATE_TABLE_COPIES_SCRIPT = 'create_table_copies.sql'
DATABASE_NAME = 'hotel-management'
JSON_FILE = 'Reservations.json'

def create_database(script):
    if script == CREATE_DATABASE_SCRIPT:
        print("Create Database: Started")
    else:
        print("Create Table Copies: Started")
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()

        # Read SQL file
        with open(script, 'r', encoding='utf-8') as sql_file:
            sql_script = sql_file.read()

        # Execute
        cursor.executescript(sql_script)

        # Commit
        conn.commit()

        if script == CREATE_DATABASE_SCRIPT:
            print("Create Database: Done")
        else:
            print("Create Table Copies: Done")

    except sqlite3.Error as e:
        print(f"Create Database Error: {e}")
    finally:
        if conn:
            conn.close()


def insert_all():
    print("Insert Data in ALL Table: Started")
    try:
        # Load the JSON
        with open(JSON_FILE, 'r') as file:
            data = json.load(file)

        # Connect to the database
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()

        # Values to insert
        values_to_insert = [
            (
                item.get('Room'),
                item.get('Checkin'),
                item.get('Checkout'),
                item.get('Nombre'),
                item.get('Country'),
                item.get('Pax'),
                item.get('ReservDate')
            )
            for item in data
        ]

        # Insert
        insert_query = '''
            INSERT INTO `ALL` (Room, Checkin, Checkout, Nombre, Country, Pax, ReservDate)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        '''
        cursor.executemany(insert_query, values_to_insert)

        # Commit
        conn.commit()
        print("Insert Data in ALL Table: Done")


    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        if conn:
            conn.close()

def all_to_tables():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    print("Read From ALL And Insert To Tables: Started")
    # Start time
    start_time = time.perf_counter()

    try:
        # Populate COUNTRY
        cursor.execute('''
            INSERT OR IGNORE INTO COUNTRY (country_code, country_name)
            SELECT DISTINCT Country, 
                   CASE Country 
                       WHEN 'DE' THEN 'Germany' 
                       WHEN 'ES' THEN 'Spain' 
                       WHEN 'UK' THEN 'United Kingdom' 
                       ELSE 'Unknown' 
                   END
            FROM `ALL`
        ''')

        # Populate ROOM
        cursor.execute('SELECT DISTINCT Room FROM `ALL`')
        rooms = cursor.fetchall()
        for room_num in rooms:
            random_price = round(random.uniform(75, 600), 2)
            cursor.execute('INSERT OR IGNORE INTO ROOM (room_number, price) VALUES (?, ?)',
                           (room_num[0], random_price))

        # Populate CLIENT table
        cursor.execute('''
            INSERT OR IGNORE INTO CLIENT (full_name, country_code)
            SELECT DISTINCT Nombre, Country FROM `ALL`
        ''')

        # Populate RESERVATION table
        cursor.execute('''
            INSERT INTO RESERVATION (room_number, client_id, checkin_date, checkout_date, reservation_date, pax)
            SELECT a.Room, c.client_id, a.Checkin, a.Checkout, a.ReservDate, a.Pax
            FROM `ALL` a
            JOIN CLIENT c ON a.Nombre = c.full_name
        ''')

        conn.commit()

        # Stop Time
        end_time = time.perf_counter()
        execution_time = (end_time - start_time) * 1000 # Convert to milliseconds

        print("Read From ALL And Insert To Tables: Done")
        print(f"Total Execution Time: {execution_time:.4f} ms")

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
    finally:
        conn.close()

def all_to_tables_procedure():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    print("Read From ALL And Insert To Tables Procedure: Started")

    cursor.execute("PRAGMA foreign_keys = ON;")

    # Start Timer
    start_time = time.perf_counter()

    try:
        # Execute procedure

        # Populate COUNTRY2
        cursor.execute("""
            INSERT OR IGNORE INTO COUNTRY2 (country_code, country_name)
            SELECT DISTINCT Country, 'Full Name for ' || Country FROM `ALL`
        """)

        # Populate ROOM2
        cursor.execute("SELECT DISTINCT Room FROM `ALL`")
        rooms = cursor.fetchall()
        for r in rooms:
            cursor.execute("INSERT OR IGNORE INTO ROOM2 (room_number, price) VALUES (?, ?)",
                           (r[0], round(random.uniform(100, 500), 2)))

        # Populate CLIENT2
        cursor.execute("""
            INSERT OR IGNORE INTO CLIENT2 (full_name, country_code)
            SELECT DISTINCT Nombre, Country FROM `ALL`
        """)

        # Populate RESERVATION2
        cursor.execute("""
            INSERT INTO RESERVATION2 (room_number, client_id, checkin_date, checkout_date, reservation_date, pax)
            SELECT a.Room, c.client_id, a.Checkin, a.Checkout, a.ReservDate, a.Pax
            FROM `ALL` a
            JOIN CLIENT2 c ON a.Nombre = c.full_name
        """)

        conn.commit()

        # Stop Time
        end_time = time.perf_counter()
        execution_time = (end_time - start_time) * 1000

        print("Read From ALL And Insert To Tables Procedure: Done")
        print(f"Total Execution Time: {execution_time:.4f} ms")

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    create_database(CREATE_DATABASE_SCRIPT)
    print("---------------")
    insert_all()
    print("---------------")
    all_to_tables()
    print("---------------")
    create_database(CREATE_TABLE_COPIES_SCRIPT)
    print("---------------")
    all_to_tables_procedure()
    print("---------------")
