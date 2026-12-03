PRAGMA foreign_keys=OFF;
BEGIN TRANSACTION;
CREATE TABLE booking (
	id INTEGER NOT NULL, 
	guest_id INTEGER NOT NULL, 
	room_id INTEGER NOT NULL, 
	employee_id INTEGER, 
	booked_at DATETIME NOT NULL, 
	check_in_date DATE NOT NULL, 
	check_out_date DATE NOT NULL, 
	status VARCHAR NOT NULL, 
	PRIMARY KEY (id), 
	CHECK (check_out_date > check_in_date), 
	FOREIGN KEY(guest_id) REFERENCES guest (id), 
	FOREIGN KEY(room_id) REFERENCES room (id), 
	FOREIGN KEY(employee_id) REFERENCES employee (id)
);
INSERT INTO "booking" VALUES(1,1,1,1,'2026-12-01 10:00:00.000000','2026-12-10','2026-12-13','checked_in');
INSERT INTO "booking" VALUES(2,2,2,NULL,'2026-12-02 11:00:00.000000','2026-12-11','2026-12-14','cancelled');
CREATE TABLE employee (
	id INTEGER NOT NULL, 
	last_name VARCHAR NOT NULL, 
	first_name VARCHAR NOT NULL, 
	middle_name VARCHAR, 
	position VARCHAR NOT NULL, 
	phone VARCHAR, 
	PRIMARY KEY (id)
);
INSERT INTO "employee" VALUES(1,'Соколова','Мария',NULL,'Администратор',NULL);
CREATE TABLE guest (
	id INTEGER NOT NULL, 
	last_name VARCHAR NOT NULL, 
	first_name VARCHAR NOT NULL, 
	middle_name VARCHAR, 
	phone VARCHAR, 
	email VARCHAR, 
	PRIMARY KEY (id)
);
INSERT INTO "guest" VALUES(1,'Иванова','Анна',NULL,'+70000000001',NULL);
INSERT INTO "guest" VALUES(2,'Петров','Иван',NULL,NULL,'ivan@example.test');
CREATE TABLE payment (
	id INTEGER NOT NULL, 
	booking_id INTEGER NOT NULL, 
	paid_at DATETIME NOT NULL, 
	amount NUMERIC(10, 2) NOT NULL, 
	method VARCHAR NOT NULL, 
	PRIMARY KEY (id), 
	CHECK (amount > 0), 
	FOREIGN KEY(booking_id) REFERENCES booking (id)
);
INSERT INTO "payment" VALUES(1,1,'2026-12-01 10:10:00.000000',3500,'card');
INSERT INTO "payment" VALUES(2,1,'2026-12-10 14:30:00.000000',7000,'cash');
CREATE TABLE provided_service (
	id INTEGER NOT NULL, 
	stay_id INTEGER NOT NULL, 
	service_id INTEGER NOT NULL, 
	provided_at DATETIME NOT NULL, 
	quantity INTEGER NOT NULL, 
	unit_price NUMERIC(10, 2) NOT NULL, 
	PRIMARY KEY (id), 
	CHECK (quantity > 0), 
	CHECK (unit_price >= 0), 
	FOREIGN KEY(stay_id) REFERENCES stay (id), 
	FOREIGN KEY(service_id) REFERENCES service (id)
);
INSERT INTO "provided_service" VALUES(1,1,1,'2026-12-11 09:00:00.000000',2,500);
CREATE TABLE room (
	id INTEGER NOT NULL, 
	room_number VARCHAR NOT NULL, 
	floor INTEGER NOT NULL, 
	category_id INTEGER NOT NULL, 
	status VARCHAR NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (room_number), 
	FOREIGN KEY(category_id) REFERENCES room_category (id)
);
INSERT INTO "room" VALUES(1,'101',1,1,'ready');
INSERT INTO "room" VALUES(2,'201',2,2,'ready');
INSERT INTO "room" VALUES(3,'102',1,1,'maintenance');
CREATE TABLE room_category (
	id INTEGER NOT NULL, 
	name VARCHAR NOT NULL, 
	capacity INTEGER NOT NULL, 
	base_price NUMERIC(10, 2) NOT NULL, 
	description VARCHAR, 
	PRIMARY KEY (id), 
	CHECK (capacity > 0), 
	CHECK (base_price >= 0)
);
INSERT INTO "room_category" VALUES(1,'Стандарт',2,3500,NULL);
INSERT INTO "room_category" VALUES(2,'Люкс',2,6000,NULL);
CREATE TABLE service (
	id INTEGER NOT NULL, 
	name VARCHAR NOT NULL, 
	description VARCHAR, 
	price NUMERIC(10, 2) NOT NULL, 
	PRIMARY KEY (id), 
	CHECK (price >= 0)
);
INSERT INTO "service" VALUES(1,'Завтрак',NULL,500);
INSERT INTO "service" VALUES(2,'Стирка',NULL,300);
CREATE TABLE stay (
	id INTEGER NOT NULL, 
	booking_id INTEGER NOT NULL, 
	actual_check_in DATETIME NOT NULL, 
	actual_check_out DATETIME, 
	PRIMARY KEY (id), 
	CHECK (actual_check_out IS NULL OR actual_check_out >= actual_check_in), 
	UNIQUE (booking_id), 
	FOREIGN KEY(booking_id) REFERENCES booking (id)
);
INSERT INTO "stay" VALUES(1,1,'2026-12-10 14:00:00.000000',NULL);
COMMIT;
PRAGMA foreign_keys=ON;
