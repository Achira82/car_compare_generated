
from schemas import VehicleSpecs, ComparisonScore

def score_pair(a: VehicleSpecs, b: VehicleSpecs):
    scores = []

    # Performance proxy using power & torque if available
    perf_a = (a.power_hp or 0) * 0.7 + (a.torque_nm or 0) * 0.3
    perf_b = (b.power_hp or 0) * 0.7 + (b.torque_nm or 0) * 0.3
    scores.append(ComparisonScore(
        category="Performance",
        a_score=perf_a, b_score=perf_b,
        rationale="Weighted power/torque proxy"
    ))

    # Economy proxy (higher km/L better)
    eco_a = (a.economy_km_per_l or 0)
    eco_b = (b.economy_km_per_l or 0)
    scores.append(ComparisonScore(
        category="Efficiency",
        a_score=eco_a, b_score=eco_b,
        rationale="Higher km/L is better"
    ))

    # Very simple winner for now: sum normalized values (not normalized here)
    sum_a = perf_a + eco_a
    sum_b = perf_b + eco_b
    winner = "A" if sum_a > sum_b else ("B" if sum_b > sum_a else "Tie")

    return scores, winner
