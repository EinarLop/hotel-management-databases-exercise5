CREATE TABLE IF NOT EXISTS COUNTRY2 (
    country_code CHAR(2) PRIMARY KEY,
    country_name VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS ROOM2 (
    room_number INT PRIMARY KEY,
    price DECIMAL(10, 2) NOT NULL
);

CREATE TABLE IF NOT EXISTS CLIENT2 (
    client_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name VARCHAR(100) NOT NULL,
    country_code CHAR(2),
    FOREIGN KEY (country_code) REFERENCES COUNTRY(country_code)
);

CREATE TABLE IF NOT EXISTS RESERVATION2 (
    reservation_id INTEGER PRIMARY KEY AUTOINCREMENT,
    room_number INT,
    client_id INT,
    checkin_date DATE NOT NULL,
    checkout_date DATE NOT NULL,
    reservation_date DATE NOT NULL,
    pax INT NOT NULL,
    FOREIGN KEY (room_number) REFERENCES ROOM(room_number),
    FOREIGN KEY (client_id) REFERENCES CLIENT(client_id)
);