
from .listings_base import get_html
from bs4 import BeautifulSoup
from typing import List
from schemas import Listing

def search_riyasewana(query: str) -> List[Listing]:
    q = query.replace(' ','+')
    url = f"https://riyasewana.com/search?f=0&q={q}"
    html = get_html(url)
    soup = BeautifulSoup(html, "lxml")
    out: List[Listing] = []
    for li in soup.select("div.item") or []:
        a = li.select_one("a")
        if not a:
            continue
        title = (a.text or "").strip()
        href = a.get("href","")
        out.append(Listing(site="riyasewana.com", title=title, url=href))
    return out
