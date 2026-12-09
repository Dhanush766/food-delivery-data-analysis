-- MySQL 8.0
-- Step 1: create database, table and load the cleaned CSV

CREATE DATABASE IF NOT EXISTS food_delivery;
USE food_delivery;

DROP TABLE IF EXISTS orders;

CREATE TABLE orders (
    order_id            VARCHAR(10) PRIMARY KEY,
    customer_id         VARCHAR(10),
    order_date          DATE,
    order_time          VARCHAR(5),
    city                VARCHAR(30),
    restaurant_id       INT,
    restaurant_name     VARCHAR(50),
    cuisine             VARCHAR(30),
    order_value         DECIMAL(10,2),
    discount            DECIMAL(10,2),
    delivery_fee        DECIMAL(10,2),
    payment_method      VARCHAR(30),
    distance_km         DECIMAL(5,1),
    prep_time_min       INT,
    delivery_time_min   INT NULL,
    delivery_partner_id VARCHAR(10),
    customer_rating     INT NULL,
    order_status        VARCHAR(15),
    is_raining          VARCHAR(3),
    order_hour          INT,
    month               VARCHAR(7),
    day_of_week         VARCHAR(10),
    is_weekend          VARCHAR(5),
    net_order_value     DECIMAL(10,2),
    revenue             DECIMAL(10,2),
    time_of_day         VARCHAR(10),
    delivery_speed      VARCHAR(20) NULL
);

-- Update the path to where you saved the file.
-- If you get error 3948 / 1290, run: SET GLOBAL local_infile = 1;
-- and connect with:  mysql --local-infile=1 -u root -p
LOAD DATA LOCAL INFILE 'data/cleaned/food_delivery_cleaned.csv'
INTO TABLE orders
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(order_id, customer_id, order_date, order_time, city, restaurant_id, restaurant_name, cuisine,
 order_value, discount, delivery_fee, payment_method, distance_km, prep_time_min,
 @delivery_time_min, delivery_partner_id, @customer_rating, order_status, is_raining,
 order_hour, month, day_of_week, is_weekend, net_order_value, revenue, time_of_day,
 @delivery_speed)
SET delivery_time_min = NULLIF(@delivery_time_min, ''),
    customer_rating   = NULLIF(@customer_rating, ''),
    delivery_speed    = NULLIF(@delivery_speed, '');

-- Sanity checks
SELECT COUNT(*) AS total_rows FROM orders;                 -- expect 5000
SELECT order_status, COUNT(*) FROM orders GROUP BY order_status;
