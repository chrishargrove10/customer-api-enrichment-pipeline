DROP TABLE IF EXISTS enriched_customers;

CREATE TABLE enriched_customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(10),
    zip VARCHAR(10),
    industry VARCHAR(100),
    arr INTEGER,
    seats INTEGER,
    customer_stage VARCHAR(50),
    api_city VARCHAR(100),
    api_state VARCHAR(100),
    api_state_abbreviation VARCHAR(10),
    country VARCHAR(100),
    latitude NUMERIC(10, 6),
    longitude NUMERIC(10, 6),
    region VARCHAR(50),
    arr_tier VARCHAR(50),
    seat_tier VARCHAR(50),
    customer_priority VARCHAR(50),
    location_validation_status VARCHAR(100),
    enrichment_status VARCHAR(100)
);
