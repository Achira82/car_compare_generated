
from .listings_base import get_html
from bs4 import BeautifulSoup
from typing import List
from schemas import Listing

def search_patpat(query: str) -> List[Listing]:
    q = query.replace(' ','%20')
    url = f"https://www.patpat.lk/car?keyword={q}"
    html = get_html(url)
    soup = BeautifulSoup(html, "lxml")
    out: List[Listing] = []
    for card in soup.select(".vehicle-card, .card") or []:
        a = card.select_one("a")
        if not a:
            continue
        title = (a.text or "").strip()
        href = a.get("href","")
        if href and href.startswith("/"):
            href = "https://www.patpat.lk" + href
        out.append(Listing(site="patpat.lk", title=title, url=href))
    return out
