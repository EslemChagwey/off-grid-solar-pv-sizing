"""Size an off-grid photovoltaic system from a list of appliances.

Run:  python pv_sizing.py
"""
from math import ceil

# name: (power in W, hours of use per day)
LOADS = {
    "Refrigerator": (600, 24),
    "Air conditioner": (1500, 5),
    "Washing machine": (550, 1),
    "TV": (150, 4),
    "Laptop": (70, 5),
    "Lighting": (100, 3),
}


def size_system(loads, losses=0.25, autonomy_days=2, depth_of_discharge=0.80,
                peak_sun_hours=3.0, module_wp=340, modules_in_series=2,
                battery_v=12, battery_ah=200, margin=1.25):
    """Return the main sizing results as a dictionary."""
    peak_w = sum(p for p, _ in loads.values())
    load_wh = sum(p * h for p, h in loads.values())
    energy_wh = load_wh / (1 - losses)

    # Usual rule for choosing the battery voltage
    if peak_w < 400:
        bus_v = 12
    elif peak_w < 1500:
        bus_v = 24
    else:
        bus_v = 48

    capacity_ah = energy_wh * autonomy_days / (bus_v * depth_of_discharge)
    series = bus_v // battery_v
    branches = ceil(capacity_ah / battery_ah)

    required_wp = energy_wh / peak_sun_hours
    strings = ceil(required_wp / module_wp / modules_in_series)
    modules = strings * modules_in_series
    installed_wp = modules * module_wp

    return {
        "Peak power (W)": peak_w,
        "Daily consumption (Wh)": load_wh,
        "Energy to produce (Wh/day)": round(energy_wh),
        "Battery voltage (V)": bus_v,
        "Required capacity (Ah)": round(capacity_ah),
        "Batteries in series": series,
        "Parallel branches": branches,
        "Total batteries": series * branches,
        "Required PV power (Wp)": round(required_wp),
        "Modules": modules,
        "Installed PV power (Wp)": installed_wp,
        "Charge current with margin (A)": round(installed_wp / bus_v * margin),
        "Inverter power with margin (W)": ceil(peak_w * margin),
    }


if __name__ == "__main__":
    for name, value in size_system(LOADS).items():
        print(f"{name:<34}{value:>8}")
