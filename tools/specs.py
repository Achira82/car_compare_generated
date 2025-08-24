
from schemas import VehicleKey, VehicleSpecs

def fetch_specs(key: VehicleKey) -> VehicleSpecs:
    # Stub implementation. Replace with scraping or DB lookup.
    # You can seed some defaults for demo.
    defaults = {
        ("Honda","Civic",2018): dict(engine="1.5L Turbo I4", power_hp=174, torque_nm=220, transmission="CVT", drivetrain="FWD", fuel_type="Petrol", economy_km_per_l=17.0),
        ("Toyota","Corolla",2018): dict(engine="2.0L I4", power_hp=169, torque_nm=200, transmission="CVT", drivetrain="FWD", fuel_type="Petrol", economy_km_per_l=16.0),
    }
    d = defaults.get((key.make, key.model, key.year), {})
    return VehicleSpecs(
        key=key,
        engine=d.get("engine"),
        power_hp=d.get("power_hp"),
        torque_nm=d.get("torque_nm"),
        transmission=d.get("transmission"),
        drivetrain=d.get("drivetrain"),
        fuel_type=d.get("fuel_type"),
        economy_km_per_l=d.get("economy_km_per_l"),
        dimensions_mm=None,
        weight_kg=None,
        cargo_l=None,
        safety={},
        features={},
    )
