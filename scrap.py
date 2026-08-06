"""
Usage:
    python scrap.py search "external harddrive"
    python scrap.py product "external harddrive" "WD 1TB External Hard Drive"
"""
import sys
import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0"}

def search_products(term: str) -> dict:
    """
    search mdcomputers for `term` and return {product_name: details_dict}
    """
    url = "https://mdcomputers.in/index.php?route=product/search"
    resp = requests.get(url, headers=HEADERS, params={"search": term}, timeout=20)
    soup = BeautifulSoup(resp.text, "html.parser")

    products = {}
    for card in soup.select(".product-layout, .product-thumb"):
        name_tag = card.select_one(".caption h4 a, h4 a")
        if not name_tag:
            continue
        price_tag = card.select_one(".price")
        img_tag = card.select_one("img")

        name = name_tag.get_text(strip=True)
        products[name] = {
            "name": name,
            "price": price_tag.get_text(" ", strip=True) if price_tag else None,
            "url": name_tag.get("href"),
            "image": (img_tag.get("data-src") or img_tag.get("src")) if img_tag else None,
        }

    return products


def get_product(term: str, product_name: str) -> dict:
    """
    search for `term`, then return details for `product_name` (exact match).
    """
    products = search_products(term)
    return products.get(product_name, {})


if __name__ == "__main__":
    mode = sys.argv[1] 

    if mode == "search":
        result = search_products(sys.argv[2])
    elif mode == "product":
        result = get_product(sys.argv[2], sys.argv[3])
    else:
        print("Usage: python scrap.py search <term>")
        print("       python scrap.py product <term> <product_name>")
        sys.exit(1)

    print(result)