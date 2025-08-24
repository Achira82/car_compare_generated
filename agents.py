
from crewai import Agent
from crewai_tools import ScrapeWebsiteTool

scraper = ScrapeWebsiteTool()

SpecResearcher = Agent(
    role="Vehicle Spec Researcher",
    goal=("Find accurate, canonical specs for Sri Lankan market or nearest global spec "
          "for the given make+model+year."),
    backstory=("Knows how to reconcile conflicting specs from multiple sources; "
               "prefers manufacturer data; cites sources in notes."),
    verbose=True,
    allow_delegation=False,
    tools=[scraper],
)

SpecNormalizer = Agent(
    role="Spec Normalizer",
    goal="Normalize raw specs into the canonical schema with consistent units & fields.",
    backstory="Converts hp↔kW, lb-ft↔Nm, L/100km↔km/L and fills missing values if inferable.",
    verbose=True,
    allow_delegation=False,
)

ComparisonAnalyst = Agent(
    role="Comparison Analyst",
    goal=("Compare vehicles across performance, efficiency, safety, features, practicality, "
          "and value; provide category scores and a clear rationale."),
    backstory="Objective and data-driven with consumer-friendly explanations.",
    verbose=True,
    allow_delegation=False,
)

ListingsHunter = Agent(
    role="Listings Hunter",
    goal=("Find current Sri Lankan ads for the given vehicles on ikman.lk, riyasewana.com, "
          "and patpat.lk using the provided adapters."),
    backstory="Understands each site's quirks; yields structured results only.",
    verbose=True,
    allow_delegation=False,
)

ListingsRanker = Agent(
    role="Listings Deduper & Ranker",
    goal="Merge and deduplicate listings; rank by value (price vs year/mileage).",
    backstory="Prefers complete, credible listings; flags outliers.",
    verbose=True,
    allow_delegation=False,
)

Presenter = Agent(
    role="Summary Presenter",
    goal="Assemble FinalOutput JSON and a crisp buyer-facing summary.",
    backstory="Clear communicator with a focus on practical recommendations.",
    verbose=True,
    allow_delegation=False,
)
