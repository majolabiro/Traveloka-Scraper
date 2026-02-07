# Traveloka Hotel Rates Scraper

A Python scraper that extracts hotel rates from Traveloka using their internal API. Uses only the `requests` library (no BeautifulSoup).

## How to Run

```bash
pip install requests
cd scripts
python traveloka_scraper.py
```

## What it Extracts

Sample output for one rate:
```json
{
  "room_name": "Honeymoon Pool View",
  "rate_name": "Without Breakfast",
  "shown_currency": "EUR",
  "shown_price": {
    "rate name": "Without Breakfast"
  },
  "net_price": 52.7,
  "cancellation policy": "Non Refundable",
  "breakfast": "Without Breakfast",
  "number_of_guests": 2,
  "taxes_amount": 9.33,
  "total_price": 62.03,
  "original_price": 68.51,
  "shown_price_per_stay": 62.03,
  "net_price_per_stay": 52.7,
  "total_price_per_stay": 62.03
}
```

## How I Found the API

1. Opened the hotel page in Chrome
2. Opened DevTools (F12) -> Network tab -> filtered by Fetch/XHR
3. Refreshed the page and found the `rooms` request
4. Copied the request as cURL and analyzed headers/payload

The endpoint is: `POST https://www.traveloka.com/api/v2/hotel/search/rooms`

## Bot Protection

Traveloka uses DataDome and AWS WAF for bot protection. The cookies expire in about 1-2 minutes, so you need fresh cookies from the browser to run a live demo.

To get fresh cookies:
1. Open the hotel page in Chrome
2. DevTools -> Network -> find `rooms` request
3. Right-click -> Copy as cURL
4. Update the COOKIES dict in the script
5. Run immediately

## Files

- `scripts/traveloka_scraper.py` - main script
- `scripts/rates.json` - output with extracted rates
- `scripts/raw_response.json` - raw API response for debugging

## Notes

- Cookies expire fast (~1-2 min) due to bot protection
- The script saves raw API response for debugging
- Deep links are generated programmatically
