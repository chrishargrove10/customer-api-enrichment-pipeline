import pandas as pd
from pathlib import Path
from fetch_zip_profile import fetch_zip_profile

RAW_CUSTOMERS_PATH = Path("data/raw/customers.csv")
ENRICHED_CUSTOMERS_PATH = Path("data/processed/enriched_customers.csv")

def enrich_customer_records():
    customers = pd.read_csv(RAW_CUSTOMERS_PATH, dtype={"zip": str})
    enriched_rows = []

    for _, customer in customers.iterrows():
        zip_code = customer["zip"]

        try:
            zip_profile = fetch_zip_profile(zip_code)
            enriched_customer = {
                **customer.to_dict(),
                "api_city": zip_profile["city"],
                "api_state": zip_profile["state"],
                "api_state_abbreviation": zip_profile["state_abbreviation"],
                "country": zip_profile["country"],
                "latitude": zip_profile["latitude"],
                "longitude": zip_profile["longitude"],
                "enrichment_status": "Success",
            }

        except Exception as error:
            enriched_customer = {
                **customer.to_dict(),
                "api_city": None,
                "api_state": None,
                "api_state_abbreviation": None,
                "country": None,
                "latitude": None,
                "longitude": None,
                "enrichment_status": f"Failed: {error}",
            }

        enriched_rows.append(enriched_customer)

    enriched_customers = pd.DataFrame(enriched_rows)

    ENRICHED_CUSTOMERS_PATH.parent.mkdir(parents=True, exist_ok=True)
    enriched_customers.to_csv(ENRICHED_CUSTOMERS_PATH, index=False)

    return enriched_customers

def main():
    enriched_customers = enrich_customer_records()

    print("Customer enrichment complete.")
    print(f"Saved enriched records to: {ENRICHED_CUSTOMERS_PATH}")
    print()
    print(enriched_customers[[
        "customer_id",
        "customer_name",
        "zip",
        "api_city",
        "api_state_abbreviation",
        "enrichment_status"
    ]])

if __name__ == "__main__":
    main()
