import requests
import json
from datetime import datetime, timedelta

# config
BASE_URL = "https://www.traveloka.com"
API_ENDPOINT = "https://www.traveloka.com/api/v2/hotel/search/rooms"

# headers from browser devtools
HEADERS = {
    "accept": "*/*",
    "accept-language": "en-GB,en-US;q=0.9,en;q=0.8",
    "content-type": "application/json",
    "origin": "https://www.traveloka.com",
    "referer": "https://www.traveloka.com/en-en/hotel/detail?spec=20-02-2026.21-02-2026.1.1.HOTEL.3000020021237.PRIME%20TOWN%20-%20Posh%20%26%20Port%20Hotel%20PHUKET.2&cur=EUR",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    "t-a-v": "262289",
    "tv-clientsessionid": "T1-web.01KGVX6746FQSK3T2GSSFJSQKA",
    "tv-country": "EN",
    "tv-currency": "EUR",
    "tv-language": "en_EN",
    "tv-mcc-id": "01KGW1DFZQSDJ8AZT17B3B6ZGJ",
    "www-app-version": "release_webacd_20260129-20295a49eb",
    "x-client-interface": "desktop",
    "x-did": "MDFLR0NZWkEyNzg1TjRGME1ZQzlBM1JGR0g=",
    "x-domain": "accomRoom",
    "x-route-prefix": "en-en",
}

#datadome
#aws-waf-token
#clientSessionId
#tv_mcc_id
#tvl
#tvs

COOKIES = {
    'datadome': 'nYCFCoFNnItSeAui4QKuplYkXSHwVqixMak8vgGjV1g8tI76FzQeXb6vg4p4QU3S1j489sVlweIyma0G9v9Skie11lFgh3DktpGU603y6Tb0_9IxZ6fj14HST4HEo9Eo',
    'aws-waf-token': '06c342af-19b8-4177-a173-60efb84f94eb:DgoAarpZYNkGAAAA:vNHvyHXUMfVGj5o1s70tNPJaClbL4cVS1BxhcL2MMfEkBhOri3PbJ02ifUkCSIhGlKux4Kbn+3saMNYMI8bJCh4ofRjPB9gVPGtrUhuubWD1tyEV2gj4vFv6vRdIiC+wKq9wayLxAkAqZ3+wOrIAC69yc8nhy7u6qvdYLkIJDz5+7Ml9RCzupJW2lJcW9NzSBnOOZWi7NsMFAI9f5Yil+p/KmzzvMh4i7reo8g23v0Y+t6bbIW9XMBJKtOxhWGlbKEkQ',
    "tv_cs": "1",
    'clientSessionId': 'T1-web.01KGVX6746FQSK3T2GSSFJSQKA',
    'tv_mcc_id': '01KGW1DFZQSDJ8AZT17B3B6ZGJ',
    "selectedCurrency": "EUR",
    "selectedLocale": "en_EN",
    "countryCode": "AL",
    'tvl': 'qgdHX7GvehrD9XH5a3S4PUiOJGezXQ9yizVaSxTklwrLYY64AE4apiD1qmHRGaV8gGAQoV6xR5wi1hxtboYegx0JoHbuxL9J5IDMykh7yrn/kmgjvZe3CXlrOt5A94G1h8SGYm0D03zEW7S7g02l9zkAPbkMGQ6AJj+0Bs51j2fMXYsVBn+5PUJosr+eNX59nhZdINYPKho6cxUsdpn/Gb+WjCOf4I4P3JVUPlFonU/rYJNq2ABObfEy1s87ibeRvkYjM2Ei377b9mWfzxDAr14voRkOHGCsllO+CBzImR/M0WMA1zSky7I1/5su3gOqUClJcFpwQtVoXVeaQMAUrdBjGsMUifh49TxdCx4Ls9t4InDreNX0wJD4f8pEzElnxbVWc9mUJC6U6r8wkx04c+4CDTx/jJt5ZXoEQTwGFtkhtjC/MZMQuPp+uEftXfMtVUsM8ZFAHVHgtoM4upEipza2qwhESpi0U8KBR2ussMyOeAqX7qlKEq/7KHZ+x0xxuSXd0NX5m5i/njWUYpQCbJUF6IEMclGMvtdbudeGbc8=',
    'tvs': 'qgdHX7GvehrD9XH5a3S4PXWKx93/3Xi103f/kPpnhg1bZDseRf9OlZXYORY6/RXUUrc6H+WBXJ8wUnoZ8p0GoDhI/BgYGEGomfMgykiHogYDZwkQHhWopFnkTPucrPBCd+gyQzq70AhHhvg65it3EHJ8QJVLDxjwhIbxYg4fKH9bPZBZuDO5H0NNMHQUyz3U1N+0NjAmWhSTtggf9gIHJIaLKSmYGn4epBOkel7pAXzPkhHPU99V4a5Rb7AdAhNInaDa3Zu+ugCMzIkIWzqdhtDYujlFertFI4RUl6A03U+3NsKhJDtFI1afSbeKadSyXEw2bImmv0C+7A4wSqGznc3wWdOLlzemGQX5jLyfTlxEdYRysLJ71VelKsa9udbYV5cQX4anUNzaL606YycLH70YCXf/K1eAzO+N1JUtilCA/DCD+vLcgVSuXSE+j6Xnx7GgrcB7r3DUwmzKdsGQzeUjgXHloMkAwfPEyD7o/XKwKdJgHAgBKJPIqxaP34J4bY95iDWxCvaH/AgGMjI9Dd/q7yc8lyWdkinrzgDBdN4=',
}


def get_default_dates():
    # if no dates given, use tomorrow
    today = datetime.now()
    check_in = (today + timedelta(days=1)).strftime("%Y-%m-%d")
    check_out = (today + timedelta(days=2)).strftime("%Y-%m-%d")
    return check_in, check_out


def format_date_for_url(date_string):
    # traveloka uses DD-MM-YYYY in urls
    parts = date_string.split("-")
    return f"{parts[2]}-{parts[1]}-{parts[0]}"


def generate_deep_link(hotel_id, hotel_name, check_in, check_out, adults=2, rooms=1):
    check_in_fmt = format_date_for_url(check_in)
    check_out_fmt = format_date_for_url(check_out)
    name_encoded = hotel_name.replace(" ", "%20").replace("&", "%26")
    spec = f"{check_in_fmt}.{check_out_fmt}.{adults}.{rooms}.HOTEL.{hotel_id}.{name_encoded}.{adults}"
    return f"{BASE_URL}/en-en/hotel/detail?spec={spec}"


def parse_all_rates(api_response):
    rates = []
    
    # Drill down to the list of room types
    data = api_response.get("data", {})
    rooms_list = data.get("recommendedEntries", [])

    for room in rooms_list:
        room_name = room.get("name", "Unknown Room")
        occupancy = int(room.get("baseOccupancy", 2))
        
        # Each room has multiple price options (inventories)
        inventories = room.get("hotelRoomInventoryList", [])

        for inv in inventories:
            #gather basic rate details
            rate_name = inv.get("roomInventoryGroupOption", "Standard Rate")
            policy = inv.get("roomInventoryGroupCancellationPolicy", "Non Refundable")
            
            #logic for breakfast string
            is_breakfast = inv.get("isBreakfastIncluded", False)
            breakfast_label = "With Breakfast" if is_breakfast else "Without Breakfast"

            #handle price extraction
            #drill down once to avoid repetition
            price_data = inv.get("finalPrice", {}).get("totalPriceRateDisplay", {})
            
            #api saves as whole numbers, 3451 means 34,51 
            decimals = int(price_data.get("numOfDecimalPoint", 2))
            divisor = 10 ** decimals

            total_fare = price_data.get("totalFare", {})
            current_price = float(total_fare.get("amount", 0)) / divisor
            currency = total_fare.get("currency", "EUR")

            tax_amount = float(price_data.get("taxes", {}).get("amount", 0)) / divisor
            net_price = current_price - tax_amount

            #final rate object for this inventory
            rate_result = {
                "room_name": room_name,
                "rate_name": rate_name,
                "shown_currency": currency,
                "shown_price": {
                    "rate name": rate_name
                },
                "net_price": net_price,
                "cancellation policy": policy,
                "breakfast": breakfast_label,
                "number_of_guests": occupancy,
                "taxes_amount": tax_amount,
                "total_price": current_price,
                "original_price": None,
                "shown_price_per_stay": current_price,
                "net_price_per_stay": net_price,
                "total_price_per_stay": current_price
            }

            #check for discount, add it its diff from current price
            strike_price = inv.get("finalStrikethroughPrice", {}).get("totalPriceRateDisplay", {})
            if strike_price:
                orig_amt = strike_price.get("totalFare", {}).get("amount")
                if orig_amt:
                    original_decimal = float(orig_amt) / divisor
                    
                    if original_decimal != current_price:
                        rate_result["original_price"] = original_decimal

            rates.append(rate_result)

    return rates

# send POST request to traveloka api
def fetch_hotel_data(hotel_id, hotel_name, check_in, check_out, adults=2, rooms=1):

    check_in_parts = check_in.split("-")
    check_out_parts = check_out.split("-")

    # encode hotel name for URL, make dynamic so payload is not changed for another hotel
    hotel_name_encoded = hotel_name.replace(" ", "%20").replace("&", "%26")
    check_in_url = f"{check_in_parts[2]}-{check_in_parts[1]}-{check_in_parts[0]}"
    check_out_url = f"{check_out_parts[2]}-{check_out_parts[1]}-{check_out_parts[0]}"
    detail_url = f"https://www.traveloka.com/en-en/hotel/detail?spec={check_in_url}.{check_out_url}.1.1.HOTEL.{hotel_id}.{hotel_name_encoded}.2&cur=EUR"
    
    payload = {
        "fields": [],
        "data": {
            "contexts": {
                "hotelDetailURL": detail_url,
                "bookingId": None,
                "sourceIdentifier": "HOTEL_DETAIL",
                "shouldDisplayAllRooms": False,
                "marketingContextCapsule": {
                    "referrer_url": detail_url,
                    "page_full_url": detail_url,
                    "client_user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
                }
            },
            "prevSearchId": "undefined",
            "numInfants": 0,
            "ccGuaranteeOptions": {
                "ccInfoPreferences": ["CC_TOKEN", "CC_FULL_INFO"],
                "ccGuaranteeRequirementOptions": ["CC_GUARANTEE"]
            },
            "rateTypes": ["PAY_NOW", "PAY_AT_PROPERTY"],
            "isJustLogin": False,
            "isReschedule": False,
            "preview": False,
            "monitoringSpec": {
                "referrer": detail_url,
                "lastKeyword": hotel_name
            },
            "hotelId": hotel_id,
            "currency": "EUR",
            "labelContext": {},
            "isExtraBedIncluded": True,
            "hasPromoLabel": False,
            "supportedRoomHighlightTypes": ["ROOM"],
            "checkInDate": {
                "day": check_in_parts[2].lstrip("0"),
                "month": check_in_parts[1].lstrip("0"),
                "year": check_in_parts[0]
            },
            "checkOutDate": {
                "day": check_out_parts[2].lstrip("0"),
                "month": check_out_parts[1].lstrip("0"),
                "year": check_out_parts[0]
            },
            "numOfNights": 1,
            "numAdults": adults,
            "numRooms": rooms,
            "numChildren": 0,
            "childAges": [],
            "tid": "035c2e43-c909-4262-b8bc-8f786bb7e726"
        },
        "clientInterface": "desktop"
    }

    session = requests.Session()
    session.headers.update(HEADERS)
    for name, value in COOKIES.items():
        session.cookies.set(name, value)

    try:
        print(f"Sending request to: {API_ENDPOINT}")
        print(f"Hotel ID: {hotel_id}")
        print(f"Dates: {check_in} to {check_out}")

        response = session.post(API_ENDPOINT, json=payload, timeout=30)
        print(f"Status: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            # save raw response for debugging
            with open("raw_response.json", "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return {"success": True, "data": data, "error": None}
        else:
            return {"success": False, "data": None, "error": f"Failed with status {response.status_code}"}

    except requests.exceptions.RequestException as e:
        return {"success": False, "data": None, "error": str(e)}


def scrape_traveloka_rates(hotel_id, hotel_name, check_in=None, check_out=None, adults=2, rooms=1):
    # main function that runs everything
    if not check_in or not check_out:
        check_in, check_out = get_default_dates()

    deep_link = generate_deep_link(hotel_id, hotel_name, check_in, check_out, adults, rooms)
    print(f"Deep link: {deep_link}")

    print("\nFetching data...")
    result = fetch_hotel_data(hotel_id, hotel_name, check_in, check_out, adults, rooms)

    if not result["success"]:
        print(f"Error: {result['error']}")
        return {"success": False, "deep_link": deep_link, "rates": [], "error": result["error"]}

    print("Parsing rates...")
    rates = parse_all_rates(result["data"])
    print(f"Found {len(rates)} rates")

    return {"success": True, "deep_link": deep_link, "rates": rates, "error": None}


# run it
if __name__ == "__main__":
    print("Traveloka Scraper")
    print("-" * 40)

    HOTEL_ID = "3000020021237"
    HOTEL_NAME = "PRIME TOWN - Posh & Port Hotel PHUKET"
    CHECK_IN = "2026-02-20"
    CHECK_OUT = "2026-02-21"

    result = scrape_traveloka_rates(HOTEL_ID, HOTEL_NAME, CHECK_IN, CHECK_OUT)

    output = {
        "scraped_at": datetime.now().isoformat(),
        "hotel_id": HOTEL_ID,
        "hotel_name": HOTEL_NAME,
        "search_parameters": {
            "check_in": CHECK_IN,
            "check_out": CHECK_OUT,
            "adults": 2,
            "rooms": 1,
        },
        "deep_link": result["deep_link"],
        "rates": result["rates"],
    }

    with open("rates.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)

    print("\nSaved to rates.json")
    print(f"Total rates: {len(result['rates'])}")
