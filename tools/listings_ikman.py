
from .listings_base import get_html
from bs4 import BeautifulSoup
from typing import List
from schemas import Listing
from .normalize import parse_int

def search_ikman(query: str) -> List[Listing]:
    url = f"https://ikman.lk/en/ads/sri-lanka/cars?query={query.replace(' ', '%20')}"
    html = get_html(url)
    soup = BeautifulSoup(html, "lxml")
    out: List[Listing] = []
    for card in soup.select("[data-testid='ad-item']") or []:
        a = card.select_one("a")
        if not a:
            continue
        title = (a.text or "").strip()
        href = a.get("href", "")
        if href and href.startswith("/"):
            href = "https://ikman.lk" + href
        price_el = card.select_one("[data-testid='ad-price']")
        price = parse_int(price_el.text) if price_el else None
        out.append(Listing(site="ikman.lk", title=title, url=href, price_lkr=price))
    return out
