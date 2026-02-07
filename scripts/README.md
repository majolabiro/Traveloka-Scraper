# Traveloka Hotel Rates Scraper


A Python scraper that extracts hotel rate information from Traveloka's API. Built using only the `requests` library as required.

### Extracted Fields

| Field | Description | Example |
|-------|-------------|---------|
| `room_name` | Room type name | "Honeymoon Pool View" |
| `rate_name` | Rate plan name | "Without Breakfast" |
| `number_of_guests` | Max occupancy | 2 |
| `cancellation_policy` | Refund policy | "Non Refundable" |
| `breakfast` | Meal inclusion | "Without Breakfast" |
| `price` | Current price | 62.03 |
| `currency` | Currency code | "EUR" |
| `total_taxes` | Tax amount | 9.33 |
| `total_price` | Final price | 62.03 |
| `original_price` | Pre-discount price (if discounted) | 68.51 |
| `net_price_per_stay` | Price minus taxes per stay | 52.70 |
| `shown_price_per_stay` | Displayed price per stay | 62.03 |
| `total_price_per_stay` | Total per stay | 62.03 |
| `deep_link` | Booking URL | Generated programmatically |

---

## Quick Start

### Prerequisites

- Python 3.7+
- `requests` library

### Installation

```bash
pip install requests
```

### Run the Script

```bash
python traveloka_scraper.py
```

---

## Project Structure

```
traveloka_scraper/
└── scripts/
    ├── traveloka_scraper.py   # Main scraper
    ├── rates.json             # Output (scraped rates)
    ├── raw_response.json      # Raw API response (for debugging)
    └── README.md              # This file
```

---

## Code Structure

| Function | Purpose |
|----------|---------|
| `get_default_dates()` | Returns tomorrow/day-after as default dates |
| `format_date_for_url()` | Converts YYYY-MM-DD to DD-MM-YYYY |
| `generate_deep_link()` | Creates booking URLs programmatically |
| `parse_all_rates()` | Extracts rate data from API response |
| `fetch_hotel_data()` | Sends POST request to Traveloka API |
| `scrape_traveloka_rates()` | Main function that runs everything |

---

## How It Works

### 1. API Discovery

The scraper uses Traveloka's internal API endpoint:

```
POST https://www.traveloka.com/api/v2/hotel/search/rooms
```

This endpoint was discovered using Chrome DevTools (Network tab -> Fetch/XHR filter).

### 2. Request Structure

The API requires:
- **Headers**: Browser-like headers + Traveloka-specific headers (`tv-currency`, `tv-country`, `x-domain`)
- **Cookies**: Session cookies + bot protection tokens (`datadome`, `aws-waf-token`)
- **Payload**: JSON body with hotel ID, dates, guest count

### 3. Response Parsing

The API returns a nested JSON structure:
```
response.data.recommendedEntries[] -> rooms
  └── hotelRoomInventoryList[] -> rates for each room
      ├── roomInventoryGroupOption -> rate name
      ├── roomInventoryGroupCancellationPolicy -> cancellation
      ├── isBreakfastIncluded -> breakfast boolean
      └── finalPrice.totalPriceRateDisplay -> pricing
```

---

## Live Demo Instructions

Traveloka uses bot protection (DataDome + AWS WAF). Cookies expire within 1-2 minutes. To run a live demo:

### Step 1: Get Fresh Cookies

1. Open Chrome and go to the hotel page:
   ```
   https://www.traveloka.com/en-en/hotel/detail?spec=20-02-2026.21-02-2026.1.1.HOTEL.3000020021237.PRIME%20TOWN%20-%20Posh%20%26%20Port%20Hotel%20PHUKET.2
   ```

2. Open DevTools: Press `F12`

3. Go to **Network** tab

4. Filter by **Fetch/XHR**

5. Refresh the page and look for the `rooms` request

6. Right-click on `rooms` -> **Copy** -> **Copy as cURL (bash)**

7. Paste into a text file (e.g., `curl.txt`)

### Step 2: Extract Cookies

From the cURL command, find these cookies in the `-b` section:

| Cookie | Purpose |
|--------|---------|
| `datadome` | DataDome bot protection token |
| `aws-waf-token` | AWS WAF security token |
| `clientSessionId` | Session identifier |
| `tv_mcc_id` | Traveloka session ID |
| `tvl` | Session validation token |
| `tvs` | Session validation token |

### Step 3: Update the Script

Update the `COOKIES` dictionary in `traveloka_scraper.py` with fresh values.

### Step 4: Run Immediately

```bash
python traveloka_scraper.py
```

**Important**: Run within 1-2 minutes of getting fresh cookies!

---

## Bot Protection

### Traveloka's Protection Systems

| System | Purpose |
|--------|---------|
| **DataDome** | JavaScript-based bot detection |
| **AWS WAF** | Web Application Firewall |
| **Session Validation** | Cookie-based session tracking |

### HTTP Status Codes

| Code | Meaning | Action |
|------|---------|--------|
| 200 | Success | Data received |
| 202 | Accepted (Challenge) | DataDome challenge - need fresh cookies |
| 400 | Bad Request | Payload structure incorrect |
| 401 | Unauthorized | Cookies expired or invalid |
| 403 | Forbidden | Bot detected, blocked |

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `python is not recognized` | Install Python and add to PATH |
| `No module named 'requests'` | Run `pip install requests` |
| HTTP 401 or 403 | Cookies expired - get fresh cookies |
| HTTP 202 | DataDome challenge - get fresh cookies immediately |
| 0 rates parsed | Check `raw_response.json` for API structure changes |

---

## Limitations

1. **Cookie Expiration**: Bot protection tokens expire quickly (~1-2 minutes)
2. **No JavaScript**: `requests` library cannot execute JavaScript challenges
3. **Single Hotel**: Current implementation targets one hotel at a time

---

