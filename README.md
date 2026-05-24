# SaaS Customer API Enrichment Pipeline

A Python-based API integration project that enriches mock SaaS customer records with public ZIP code data, adds business segmentation fields, and loads the final dataset into PostgreSQL for SQL-based customer analysis.

## Project Overview

This project simulates a common SaaS workflow: taking basic customer records, enriching them with external API data, applying business rules, and preparing the results for analysis.

The pipeline starts with a raw customer CSV, calls a public ZIP code API to validate and enrich location data, adds customer segmentation fields, exports a processed dataset, and loads the results into PostgreSQL for analysis.

## Business Use Case

A SaaS company may need to enrich customer records before doing account planning, implementation research, customer segmentation, or expansion analysis.

This project shows how a basic customer dataset can be transformed into a more useful business dataset by adding:

- API-validated city and state data
- latitude and longitude
- sales region
- ARR tier
- seat tier
- customer priority
- location validation status

## Tech Stack

- Python
- pandas
- requests
- REST API
- JSON
- Postman
- CSV processing
- PostgreSQL
- SQL
- DBeaver
- Git

## Project Workflow

1. Start with a mock SaaS customer dataset.
2. Read the raw CSV with Python and pandas.
3. Call a public ZIP code API for each customer ZIP code.
4. Parse the JSON response.
5. Document the API request with a lightweight Postman collection.
6. Add API-enriched location fields.
7. Apply business segmentation rules.
8. Save the enriched output as a processed CSV.
9. Load the processed CSV into PostgreSQL.
10. Run SQL queries for customer segmentation and analysis.
11. Document the query results for portfolio review.

## Repository Structure

```text
customer-api-enrichment-pipeline/
|-- data/
|   |-- raw/
|   |   |-- customers.csv
|   |-- processed/
|       |-- enriched_customers.csv
|-- docs/
|   |-- sql_analysis_summary.md
|-- postman/
|-- sql/
|   |-- create_enriched_customers_table.sql
|   |-- customer_segmentation_analysis.sql
|-- src/
|   |-- check_setup.py
|   |-- fetch_zip_profile.py
|   |-- enrich_customers.py
|-- README.md
|-- requirements.txt
```

Note: `data/processed/` is ignored by Git because it contains generated output that can be recreated by running the pipeline.

## Key Files

| File | Purpose |
|---|---|
| `data/raw/customers.csv` | Starting mock customer dataset |
| `src/fetch_zip_profile.py` | Calls the ZIP API and returns clean location data |
| `src/enrich_customers.py` | Enriches all customer records and applies business rules |
| `sql/create_enriched_customers_table.sql` | Creates the PostgreSQL table |
| `sql/customer_segmentation_analysis.sql` | Contains analysis queries |
| `docs/sql_analysis_summary.md` | Summarizes SQL query results |
| `postman/zip_api_collection.json` | Documents the ZIP API request for manual testing |

## Enriched Fields

The enrichment script adds the following fields to the original customer data:

| Field | Description |
|---|---|
| `api_city` | City returned by the ZIP API |
| `api_state` | Full state name returned by the API |
| `api_state_abbreviation` | State abbreviation returned by the API |
| `country` | Country returned by the API |
| `latitude` | ZIP-level latitude |
| `longitude` | ZIP-level longitude |
| `region` | Business region assigned from source state |
| `arr_tier` | Customer tier based on ARR |
| `seat_tier` | Customer tier based on seat count |
| `customer_priority` | Business priority based on ARR, seats, and stage |
| `location_validation_status` | Whether source city/state matched API city/state |
| `enrichment_status` | Success or failure status for API enrichment |

## Sample Output

Example enriched customer fields:

| customer_id | customer_name | region | arr_tier | seat_tier | customer_priority | location_validation_status |
|---|---|---|---|---|---|---|
| CUST-001 | Northstar Health | West | Mid-Market | Mid-Sized Team | High | Matched |
| CUST-007 | MetroCare Clinics | Midwest | Enterprise | Large Team | High | Matched |
| CUST-009 | Pacific CloudWorks | West | Enterprise | Large Team | High | Matched |

## SQL Analysis Highlights

After loading the enriched CSV into PostgreSQL, the analysis showed:

- 10 customer records imported successfully.
- The West region had the highest total ARR at 421000.
- Five customers were flagged as high priority.
- The strategic account view returned five accounts.
- Location validation returned no exceptions, meaning all source city/state values matched the API-enriched data.

## How to Run the Project

### 1. Create and activate a virtual environment

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run the setup check

```powershell
python src\check_setup.py
```

### 4. Test one API call

```powershell
python src\fetch_zip_profile.py
```

### 5. Run the full enrichment pipeline

```powershell
python src\enrich_customers.py
```

### 6. Load the processed CSV into PostgreSQL

Create the table using:

```text
sql/create_enriched_customers_table.sql
```

Then import:

```text
data/processed/enriched_customers.csv
```

into the `enriched_customers` table.

### 7. Run the analysis queries

Use:

```text
sql/customer_segmentation_analysis.sql
```

to analyze the enriched customer dataset.

## Project Relevance

This project demonstrates practical API fluency in a customer-facing SaaS context. It shows the ability to retrieve external data, parse JSON, handle API errors, enrich customer records, apply business logic, and use SQL to turn the enriched dataset into account-level insights.

The project is relevant to Solution Consultant, Solutions Engineer, Technical Customer Success Manager, Implementation Consultant, Product Operations, and product-facing technical roles.






