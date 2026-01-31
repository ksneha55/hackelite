def generate_schedule(area):
    productivity = 50  # sqft/day
    duration_days = int(area / productivity)

    return {
        "estimated_days": duration_days,
        "phases": [
            "Planning",
            "Foundation",
            "Structure",
            "Finishing"
        ]
    }
