
from crewai import Task
from schemas import VehicleKey

def make_tasks(agents, vehicle_a: VehicleKey, vehicle_b: VehicleKey):
    SpecResearcher, SpecNormalizer, ComparisonAnalyst, ListingsHunter, ListingsRanker, Presenter = agents

    t1 = Task(
        description=(
            f"Fetch canonical specs for A={vehicle_a.model_dump()} and "
            f"B={vehicle_b.model_dump()}. Prefer manufacturer/global sources. "
            "Return two raw spec dicts with source URLs if available."
        ),
        agent=SpecResearcher,
        expected_output="Two raw spec dicts with fullest available details."
    )

    t2 = Task(
        description=("Normalize the two raw spec dicts into VehicleSpecs JSON objects with consistent units/fields."),
        agent=SpecNormalizer,
        expected_output="Two VehicleSpecs JSON objects."
    )

    t3 = Task(
        description=("Compute category-wise comparison scores and overall winner. Explain trade-offs clearly."),
        agent=ComparisonAnalyst,
        expected_output="List[ComparisonScore] and 'A'|'B'|'Tie'."
    )

    t4 = Task(
        description=(
            f"Find current Sri Lankan listings for A={vehicle_a.year} {vehicle_a.make} {vehicle_a.model} "
            f"and B={vehicle_b.year} {vehicle_b.make} {vehicle_b.model} on ikman.lk, riyasewana.com, and patpat.lk. "
            "Return as two lists of Listing objects."
        ),
        agent=ListingsHunter,
        expected_output="Two lists of Listing objects (A, B)."
    )

    t5 = Task(
        description="Merge, dedupe, and rank listings for A and B separately; remove duplicates and broken URLs.",
        agent=ListingsRanker,
        expected_output="Ranked lists for A and B."
    )

    t6 = Task(
        description=(
            "Assemble FinalOutput JSON (strictly following schema) and a short buyer-facing markdown summary."
        ),
        agent=Presenter,
        expected_output="FinalOutput JSON + markdown summary."
    )

    return [t1, t2, t3, t4, t5, t6]
