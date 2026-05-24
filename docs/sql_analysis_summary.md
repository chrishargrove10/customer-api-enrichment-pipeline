# SQL Analysis Results Summary

This document summarizes the PostgreSQL analysis performed after loading the enriched customer dataset into the customer_api_enrichment database.

## Import Validation

The enriched customer CSV was imported into the enriched_customers table.

`sql
SELECT COUNT(*) AS customer_count
FROM enriched_customers;
`

Result:

| customer_count |
|---:|
| 10 |

## ARR by Region

`sql
SELECT
    region,
    COUNT(*) AS customer_count,
    SUM(arr) AS total_arr,
    ROUND(AVG(arr), 2) AS average_arr
FROM enriched_customers
GROUP BY region
ORDER BY total_arr DESC;
`

Result:

| region | customer_count | total_arr | average_arr |
|---|---:|---:|---:|
| West | 5 | 421000 | 84200.00 |
| South | 3 | 218000 | 72666.67 |
| Midwest | 2 | 182000 | 91000.00 |

## High-Priority Customers

The high-priority customer query returned five accounts.

| customer_id | customer_name | industry | region | arr | seats | customer_stage | customer_priority |
|---|---|---|---|---:|---:|---|---|
| CUST-009 | Pacific CloudWorks | Technology | West | 125000 | 210 | Expansion | High |
| CUST-007 | MetroCare Clinics | Healthcare | Midwest | 113000 | 180 | Expansion | High |
| CUST-003 | BrightPath Finance | Financial Services | West | 97000 | 150 | Expansion | High |
| CUST-001 | Northstar Health | Healthcare | West | 84000 | 120 | Expansion | High |
| CUST-005 | SummitEd Learning | Education | South | 72000 | 110 | Expansion | High |

## Strategic Account View

The strategic account query returned the same five accounts because each matched either high-priority or enterprise account logic.

## Location Validation

`sql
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
`

Result:

No rows returned. All customer location records matched the API-enriched city and state data.

## Business Interpretation

The enriched dataset shows that the West region contains the largest share of ARR, with five customers and 421000 in total ARR. Five customers were flagged as high priority based on ARR, expansion stage, and seat count. The location validation query returned no exceptions, which means the source location data aligned with the API-enriched location fields.
