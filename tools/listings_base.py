
import time, random, requests

def get_html(url, headers=None):
    headers = headers or {
        "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    r = requests.get(url, headers=headers, timeout=20)
    r.raise_for_status()
    time.sleep(1 + random.random())
    return r.text
