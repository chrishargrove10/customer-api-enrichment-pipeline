-- 1. Preview all enriched customer records
SELECT *
FROM enriched_customers
ORDER BY customer_id;

-- 2. Customer count and ARR by region
SELECT
    region,
    COUNT(*) AS customer_count,
    SUM(arr) AS total_arr,
    ROUND(AVG(arr), 2) AS average_arr
FROM enriched_customers
GROUP BY region
ORDER BY total_arr DESC;

-- 3. High-priority customers
SELECT
    customer_id,
    customer_name,
    industry,
    region,
    arr,
    seats,
    customer_stage,
    customer_priority
FROM enriched_customers
WHERE customer_priority = 'High'
ORDER BY arr DESC;

-- 4. ARR tier breakdown
SELECT
    arr_tier,
    COUNT(*) AS customer_count,
    SUM(arr) AS total_arr,
    ROUND(AVG(seats), 2) AS average_seats
FROM enriched_customers
GROUP BY arr_tier
ORDER BY total_arr DESC;

-- 5. Industry-level customer summary
SELECT
    industry,
    COUNT(*) AS customer_count,
    SUM(arr) AS total_arr,
    ROUND(AVG(arr), 2) AS average_arr,
    ROUND(AVG(seats), 2) AS average_seats
FROM enriched_customers
GROUP BY industry
ORDER BY total_arr DESC;

-- 6. Expansion customers by region
SELECT
    region,
    customer_name,
    industry,
    arr,
    seats,
    arr_tier,
    seat_tier
FROM enriched_customers
WHERE customer_stage = 'Expansion'
ORDER BY region, arr DESC;

-- 7. Location validation review
SELECT
    customer_id,
    customer_name,
    city,
    state,
    zip,
    api_city,
    api_state_abbreviation,
    location_validation_status
FROM enriched_customers
WHERE location_validation_status <> 'Matched';

-- 8. Strategic account view
SELECT
    customer_id,
    customer_name,
    industry,
    region,
    arr,
    seats,
    arr_tier,
    seat_tier,
    customer_stage
FROM enriched_customers
WHERE customer_priority = 'High'
   OR arr_tier = 'Enterprise'
ORDER BY arr DESC;
