import pandas as pd
from pathlib import Path
from fetch_zip_profile import fetch_zip_profile

RAW_CUSTOMERS_PATH = Path("data/raw/customers.csv")
ENRICHED_CUSTOMERS_PATH = Path("data/processed/enriched_customers.csv")

REGION_BY_STATE = {
    "CA": "West",
    "AZ": "West",
    "CO": "West",
    "WA": "West",
    "TX": "South",
    "FL": "South",
    "NC": "South",
    "IL": "Midwest",
    "OH": "Midwest",
}

def assign_arr_tier(arr):
    if arr >= 100000:
        return "Enterprise"
    if arr >= 75000:
        return "Mid-Market"
    return "Growth"

def assign_seat_tier(seats):
    if seats >= 150:
        return "Large Team"
    if seats >= 100:
        return "Mid-Sized Team"
    return "Small Team"

def assign_customer_priority(arr, seats, customer_stage):
    if arr >= 100000:
        return "High"
    if customer_stage == "Expansion" and seats >= 100:
        return "High"
    if customer_stage == "Implementation":
        return "Medium"
    return "Standard"

def validate_location_match(customer, zip_profile):
    source_city = str(customer["city"]).strip().lower()
    source_state = str(customer["state"]).strip().upper()

    api_city = str(zip_profile["city"]).strip().lower()
    api_state = str(zip_profile["state_abbreviation"]).strip().upper()

    if source_city == api_city and source_state == api_state:
        return "Matched"

    if source_state == api_state:
        return "State matched, city differs"

    return "Review"

def enrich_customer_records():
    customers = pd.read_csv(RAW_CUSTOMERS_PATH, dtype={"zip": str})
    enriched_rows = []

    for _, customer in customers.iterrows():
        zip_code = customer["zip"]
        arr = int(customer["arr"])
        seats = int(customer["seats"])
        customer_stage = customer["customer_stage"]
        source_state = str(customer["state"]).strip().upper()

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
                "region": REGION_BY_STATE.get(source_state, "Other"),
                "arr_tier": assign_arr_tier(arr),
                "seat_tier": assign_seat_tier(seats),
                "customer_priority": assign_customer_priority(arr, seats, customer_stage),
                "location_validation_status": validate_location_match(customer, zip_profile),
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
                "region": REGION_BY_STATE.get(source_state, "Other"),
                "arr_tier": assign_arr_tier(arr),
                "seat_tier": assign_seat_tier(seats),
                "customer_priority": assign_customer_priority(arr, seats, customer_stage),
                "location_validation_status": "Not validated",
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
        "region",
        "arr_tier",
        "seat_tier",
        "customer_priority",
        "location_validation_status",
        "enrichment_status"
    ]])

if __name__ == "__main__":
    main()
