# Alibaba Scraper API

Scrape Alibaba with a JSON API. This repo has working Python examples for DataGuru's Alibaba scraper APIs: Alibaba Product Details and Alibaba Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Alibaba APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Alibaba Product Details](#alibaba-product-details) | Get product details from an Alibaba product URL, including quantity-based prices, minimum order, specifications, purchase options, images and supplier information. | $0.0006 | [https://dataguru.cc/apis/alibaba-product-details/](https://dataguru.cc/apis/alibaba-product-details/) |
| [Alibaba Product Search](#alibaba-product-search) | Search Alibaba by keyword and get matching wholesale products with titles, price ranges, minimum order quantities, images, and supplier details. | $0.0006 | [https://dataguru.cc/apis/alibaba-product-search/](https://dataguru.cc/apis/alibaba-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/alibaba-scraper-api.git
cd alibaba-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py alibaba-product-details
```

## Examples

Every example covers all 2 Alibaba APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O alibaba.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Alibaba Product Details

Get product details from an Alibaba product URL, including quantity-based prices, minimum order, specifications, purchase options, images and supplier information.

- Endpoint: `POST https://api.dataguru.cc/api/v1/alibaba/products/details`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/alibaba-product-details/
- Documentation: https://dataguru.cc/documentation/alibaba-product-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). Prices and currency follow this country. |
| `product_url` | string | yes | Full Alibaba product URL (e.g. https://www.alibaba.com/product-detail/Wireless-Headphones_1601749124707.html). |

**Response fields:** `product_id`, `title`, `url`, `brand`, `price`, `min_order`, `rating`, `images`, `videos`, `options`, `specifications`, `categories`, `ships_from`, `supplier`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/alibaba/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.alibaba.com/product-detail/Us-Warehouse-Direct-Sales-Noise-Cancelling_1602004873313.html"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "product_id": "1601984906560",
  "title": "Fast Delivery Over Ear Stable Connection 5.3 Trucker Headset 30M Wireless Range Single Ear Headset with Windproof Mic",
  "url": "https://www.alibaba.com/product-detail/Fast-Delivery-Over-Ear-Stable-Connection_1601984906560.html",
  "brand": null,
  "price": {
    "min_price": 12.99,
    "max_price": 14.99,
    "formatted_price": "$12.99-14.99",
    "currency": "USD",
    "unit": "piece",
    "tiers": [
      {
        "min_quantity": 1000,
        "max_quantity": 4999,
        "price": 14.99,
        "formatted_price": "$14.99"
      },
      {
        "min_quantity": 5000,
        "max_quantity": 9999,
        "price": 13.99,
        "formatted_price": "$13.99"
      }
    ]
  },
  "min_order": "1000 pieces",
  "rating": {
    "average_rating": null,
    "review_count": 0
  },
  "images": [
    "https://sc04.alicdn.com/kf/H9e748416e6724263a65d6fd5c8d333d8j.png",
    "https://sc04.alicdn.com/kf/Hb1d3b3490f31449196d367ea1b6d63e7B.jpg",
    "https://sc04.alicdn.com/kf/H1fadf71f9f6842729a40f60116fcbacbV.jpg",
    "https://sc04.alicdn.com/kf/Hcf2b99501cb94affa4a2890ee5c7a57co.jpg",
    "https://sc04.alicdn.com/kf/Hfcc704296cca441fa72978310a79b463C.jpg"
  ],
  "videos": [
    "https://gv.videocdn.alibaba.com/icbu_vod_video/video_target/gva1-f34931d3-a1ac22a4-a134933e-0c37/trans/aidc/4spey8-h264-hd.mp4?bizCode=icbu_vod_video"
  ],
  "options": {
    "Color": [
      "Black"
    ],
    "Model Number": [
      "M55"
    ]
  },
  "specifications": {
    "BT wireless": "Bluetooth v5.3",
    "Estimated Battery Life": "more than 20 hours",
    "Noise Cancelling": "Environmental Noise Cancellation (ENC)",
    "Touch Screen": "No",
    "Brand Name": "New bee",
    "Place of Origin": "Guangdong, China",
    "Battery Capacity(mAh)": "200-500mah",
    "Battery Charging Time": "1-3 hours",
    "Battery Indicator": "LED",
    "Charging Interface Type": "Type-C",
    "Chipset": "Others",
    "Codecs": "AAC",
    "Control Method": "Button Control",
    "Game atmosphere light": "No Light",
    "Headphone Form Factor": "Over Ear",
    "Material": "Metal, Plastic, Leather",
    "Private Mold": "Yes",
    "Sound Quality": "Stereo",
    "Speaker Size": "36mm",
    "Speaker Type": "Other",
    "Volume Control": "Yes",
    "Waterproof Standard": "IPX-4",
    "Wireless delay time": "less than 30 ms",
    "Audio driver type": "Dynamic",
    "Product name": "New Bee M55 over ear truck drivers headset for cell phones",
    "BT Version": "V5.3 Version",
    "Driver": "36mm",
    "Impedance": "30Ω ±15%",
    "Microphone": "Unidirectional, -40±2dB",
    "Talk Time": "85h",
    "Music Playback Time": "80h",
    "Standby Time (Powered Off)": "180 days",
    "Charging Time": "2 Hours",
    "Battery capacity": "500mAh/3.7V"
  },
  "categories": [
    "Consumer Electronics",
    "Earphone & Headphone & Accessories",
    "TWS Earphones & Headphones",
    "Noise Cancelling TWS Earphones & Headphones"
  ],
  "ships_from": "CN",
  "supplier": {
    "name": "Shenzhen Link Dream Electronics Co., Ltd.",
    "url": "https://linkdream.en.alibaba.com/company_profile.html",
    "country": "CN",
    "business_type": "Manufacturer,Trading Company",
    "years_on_platform": "14 yrs",
    "employees": "51-100",
    "response_time": "≤3h",
    "on_time_delivery_rate": "100.0%",
    "average_rating": 4.9,
    "review_count": 1205
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Alibaba Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Alibaba Product Search

Search Alibaba by keyword and get matching wholesale products with titles, price ranges, minimum order quantities, images, and supplier details.

- Endpoint: `POST https://api.dataguru.cc/api/v1/alibaba/products/search`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/alibaba-product-search/
- Documentation: https://dataguru.cc/documentation/alibaba-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 40). Default: `24`. |
| `location` | string | no | Two-letter country code (default US). Prices and currency follow this country. |
| `query` | string | yes | Search keywords in English, e.g. "wireless headphones" |

**Response fields:** `query`, `total_results`, `returned_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/alibaba/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "wireless headphones"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "wireless headphones",
  "total_results": 78564,
  "returned_results": 24,
  "results": [
    {
      "product_id": "1601984906560",
      "title": "Fast Delivery Over Ear Stable Connection 5.3 Trucker Headset 30M Wireless Range Single Ear Headset With Windproof Mic",
      "url": "https://www.alibaba.com/product-detail/Fast-Delivery-Over-Ear-Stable-Connection_1601984906560.html",
      "price": {
        "min_price": 12.99,
        "max_price": 14.99,
        "formatted_price": "$12.99-14.99",
        "currency": "USD"
      },
      "min_order": "1,000 pieces",
      "image": "https://s.alicdn.com/@sc04/kf/H9e748416e6724263a65d6fd5c8d333d8j.png_220x220.png",
      "images": [
        "https://s.alicdn.com/@sc04/kf/H9e748416e6724263a65d6fd5c8d333d8j.png_220x220.png",
        "https://s.alicdn.com/@sc04/kf/Hb1d3b3490f31449196d367ea1b6d63e7B.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/H1fadf71f9f6842729a40f60116fcbacbV.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Hcf2b99501cb94affa4a2890ee5c7a57co.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Hfcc704296cca441fa72978310a79b463C.jpg_220x220.jpg"
      ],
      "supplier": {
        "name": "Shenzhen Link Dream Electronics Co., Ltd.",
        "url": "https://linkdream.en.alibaba.com/company_profile.html",
        "country": "CN",
        "years_on_platform": "14 yrs",
        "average_rating": 4.9,
        "review_count": 49
      },
      "sponsored": true
    },
    {
      "product_id": "1602044045280",
      "title": "Wholesale Items For Business ONIKUMA X92 Gaming Headphones With Mic RGB Colouring Light Wired High Quality 3.5mm For PS5 PS4",
      "url": "https://www.alibaba.com/product-detail/Wholesale-Items-For-Business-ONIKUMA-X92_1602044045280.html",
      "price": {
        "min_price": 6.41,
        "max_price": 7.44,
        "formatted_price": "$6.41-7.44",
        "currency": "USD"
      },
      "min_order": "200 pieces",
      "image": "https://s.alicdn.com/@sc04/kf/He0cac094f95844dc9b84b064a18a944dI.jpg_220x220.jpg",
      "images": [
        "https://s.alicdn.com/@sc04/kf/He0cac094f95844dc9b84b064a18a944dI.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Hef3cf0c36b5d400fa32051977ead6bc6m.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/He5ad54e51acb48b98095a353d560146ea.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Ha382baa3b25a43d38ad0bd20b2015cd55.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/H7b789f328e3a446c9b12d9ac34aa5ae3T.jpg_220x220.jpg"
      ],
      "supplier": {
        "name": "Shenzhen Ouni Technology Co., Ltd.",
        "url": "https://oni-kuma.en.alibaba.com/company_profile.html",
        "country": "CN",
        "years_on_platform": "10 yrs",
        "average_rating": 4.9,
        "review_count": 10
      },
      "sponsored": true
    },
    {
      "product_id": "1601984954412",
      "title": "New Bee Unidirectional Mic Handsfree Driving Wireless Headset Single Ear Mono 5.3 Headphones For Semi Truck Drivers",
      "url": "https://www.alibaba.com/product-detail/New-Bee-Unidirectional-Mic-Handsfree-Driving_1601984954412.html",
      "price": {
        "min_price": 12.99,
        "max_price": 14.99,
        "formatted_price": "$12.99-14.99",
        "currency": "USD"
      },
      "min_order": "1,000 pieces",
      "image": "https://s.alicdn.com/@sc04/kf/H9f0c10a8b2894cd49b32cef4ae388f55F.jpg_220x220.jpg",
      "images": [
        "https://s.alicdn.com/@sc04/kf/H9f0c10a8b2894cd49b32cef4ae388f55F.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/H5cacb5d39f5d4f3f82c4e5c68e23db69K.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Hde0334cbd5ce4e8686211c661fb2e763g.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Ha6717fde14df44918e957dfb29c70273t.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Hb2e457b9084a4e53846359b9bd41151b2.jpg_220x220.jpg"
      ],
      "supplier": {
        "name": "Shenzhen Link Dream Electronics Co., Ltd.",
        "url": "https://linkdream.en.alibaba.com/company_profile.html",
        "country": "CN",
        "years_on_platform": "14 yrs",
        "average_rating": 4.9,
        "review_count": 49
      },
      "sponsored": true
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Alibaba Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
