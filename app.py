
import os 
from dotenv import load_dotenv
from schemas import VehicleKey
from agents import SpecResearcher, SpecNormalizer, ComparisonAnalyst, ListingsHunter, ListingsRanker, Presenter
from tasks import make_tasks
from crewai import Crew, Process

load_dotenv()

def run_compare(a: VehicleKey, b: VehicleKey):
    agents = [SpecResearcher, SpecNormalizer, ComparisonAnalyst, ListingsHunter, ListingsRanker, Presenter]
    tasks = make_tasks(agents=agents, vehicle_a=a, vehicle_b=b)

    crew = Crew(agents=agents, tasks=tasks, process=Process.sequential, verbose=True)
    result = crew.kickoff()
    print("\n===== RESULT =====\n")
    print(result)
    return result

if __name__ == "__main__":
    import argparse, json
    from pathlib import Path
    from schemas import VehicleKey
    parser = argparse.ArgumentParser(description="Compare two vehicles with CrewAI")
    parser.add_argument("--input", type=str, required=True,
                        help="Path to JSON with 'vehicle_a' and 'vehicle_b'")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    va = VehicleKey(**data["vehicle_a"])
    vb = VehicleKey(**data["vehicle_b"])

    run_compare(va, vb)
