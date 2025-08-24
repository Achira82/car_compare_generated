
from crewai import tool
from .specs import fetch_specs
from .listings_ikman import search_ikman
from .listings_riyasewana import search_riyasewana
from .listings_patpat import search_patpat
from .normalize import normalize_specs
from .scoring import score_pair

@tool("fetch_specs")
def tool_fetch_specs(make: str, model: str, year: int) -> str:
    from schemas import VehicleKey
    return fetch_specs(VehicleKey(year=year, make=make, model=model)).model_dump_json()

@tool("normalize_specs")
def tool_normalize_specs(specs_json: str) -> str:
    return normalize_specs(specs_json)

@tool("search_ikman")
def tool_search_ikman(query: str) -> str:
    from json import dumps
    return dumps([l.model_dump() for l in search_ikman(query)])

@tool("search_riyasewana")
def tool_search_riyasewana(query: str) -> str:
    from json import dumps
    return dumps([l.model_dump() for l in search_riyasewana(query)])

@tool("search_patpat")
def tool_search_patpat(query: str) -> str:
    from json import dumps
    return dumps([l.model_dump() for l in search_patpat(query)])

@tool("score_pair")
def tool_score_pair(specs_a_json: str, specs_b_json: str) -> str:
    from json import loads, dumps
    from schemas import VehicleSpecs
    a = VehicleSpecs(**loads(specs_a_json))
    b = VehicleSpecs(**loads(specs_b_json))
    scores, winner = score_pair(a, b)
    return dumps({
        "scores": [s.model_dump() for s in scores],
        "winner": winner
    })
