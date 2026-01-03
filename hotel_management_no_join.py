import json
import sqlite3
import time

DATABASE_NAME = 'hotel-management'
ALTER_DATABASE_SCRIPT = 'alter_database.sql'

def alter_database(script):
    print("Alter Database: Started")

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

        print("Alter Database: Done")

    except sqlite3.Error as e:
        print(f"Create Database Error: {e}")
    finally:
        if conn:
            conn.close()


def update_room():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    print("Update Room: Started")
    try:
        start_time = time.perf_counter()

        # Select All Reservations
        cursor.execute("SELECT Room, Checkin, Checkout FROM `ALL` ORDER BY Room")
        data = cursor.fetchall()

        # Group Data
        history = {}
        for room, checkin, checkout in data:
            if room not in history:
                history[room] = []
            history[room].append({"in": checkin, "out": checkout})

        # Update the ROOM table
        for room_id, dates in history.items():
            json_dates = json.dumps(dates)
            cursor.execute("UPDATE ROOM SET reservation_history = ? WHERE room_number = ?",
                           (json_dates, room_id))

        conn.commit()

        end_time = time.perf_counter()
        execution_time = (end_time - start_time) * 1000

        print("Update Room: Started")
        print(f"Total Execution Time: {execution_time:.4f} ms")


    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
    finally:
        conn.close()


def update_room2_procedure():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    print("Update Room2 Procedure: Started")
    try:
        # Start time
        start_time = time.perf_counter()

        # Procedure
        cursor.execute("""
            UPDATE ROOM2
            SET reservation_history = (
                SELECT json_group_array(
                    json_object('in', Checkin, 'out', Checkout)
                )
                FROM `ALL`
                WHERE `ALL`.Room = ROOM2.room_number
            )
        """)

       # Stop Time
        end_time = time.perf_counter()
        execution_time = (end_time - start_time) * 1000

        print("Update Room2 Procedure: Done")
        print(f"Total Execution Time: {execution_time:.4f} ms")

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    alter_database(ALTER_DATABASE_SCRIPT)
    print("---------------")
    update_room()
    print("---------------")
    update_room2_procedure()
    print("---------------")







