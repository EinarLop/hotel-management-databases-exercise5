CREATE TABLE IF NOT EXISTS COUNTRY (
    country_code CHAR(2) PRIMARY KEY,
    country_name VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS ROOM (
    room_number INT PRIMARY KEY,
    price DECIMAL(10, 2) NOT NULL
);

CREATE TABLE IF NOT EXISTS CLIENT (
    client_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name VARCHAR(100) NOT NULL,
    country_code CHAR(2),
    FOREIGN KEY (country_code) REFERENCES COUNTRY(country_code)
);

CREATE TABLE IF NOT EXISTS RESERVATION (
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

CREATE TABLE IF NOT EXISTS `ALL` (
    Room INT,
    Checkin DATE,
    Checkout DATE,
    Nombre VARCHAR(100),
    Country CHAR(2),
    Pax INT,
    ReservDate DATE
);