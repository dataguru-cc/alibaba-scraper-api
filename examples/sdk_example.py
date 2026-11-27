"""Alibaba scraper API: DataGuru Python SDK example.

Runs DataGuru's Alibaba APIs and prints the JSON they return:
  - Alibaba Product Details: $0.0022 per successful request ($2.20 per 1,000)
  - Alibaba Product Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py alibaba-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def alibaba_product_details(dg):
    """Alibaba Product Details: Get product details from an Alibaba product URL, including quantity-based prices, minimum order, specifications, purchase options, images and supplier information."""
    return dg.call(
        "alibaba-product-details",
        product_url="https://www.alibaba.com/product-detail/Us-Warehouse-Direct-Sales-Noise-Cancelling_1602004873313.html",
    )


def alibaba_product_search(dg):
    """Alibaba Product Search: Search Alibaba by keyword and get matching wholesale products with titles, price ranges, minimum order quantities, images, and supplier details."""
    return dg.call(
        "alibaba-product-search",
        query="wireless headphones",
    )


EXAMPLES = {
    "alibaba-product-details": alibaba_product_details,
    "alibaba-product-search": alibaba_product_search,
}
DEFAULT = ['alibaba-product-details', 'alibaba-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
