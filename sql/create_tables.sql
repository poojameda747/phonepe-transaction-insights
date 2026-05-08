CREATE DATABASE IF NOT EXISTS phonepe;
USE phonepe;

-- Aggregated Transaction Table

CREATE TABLE aggregated_transaction (
    state VARCHAR(100),
    year INT,
    quarter INT,
    transaction_type VARCHAR(100),
    transaction_count BIGINT,
    transaction_amount DOUBLE
);

-- Aggregated User Table

CREATE TABLE aggregated_user (
    state VARCHAR(100),
    year INT,
    quarter INT,
    brand VARCHAR(100),
    transaction_count BIGINT,
    percentage FLOAT,
    registered_users BIGINT,
    app_opens BIGINT
);

-- Aggregated Insurance Table

CREATE TABLE aggregated_insurance (
    state VARCHAR(100),
    year INT,
    quarter INT,
    insurance_type VARCHAR(100),
    insurance_count BIGINT,
    premium_amount DOUBLE
);