
import re
from typing import Optional

def parse_int(s: Optional[str]):
    if not s:
        return None
    digits = re.sub(r"[^\d]", "", s)
    return int(digits) if digits else None

def normalize_specs(specs_json: str) -> str:
    # Placeholder pass-through: expand with unit conversions and canonicalization.
    return specs_json
