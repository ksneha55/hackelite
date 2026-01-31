def estimate_cost(area, material_grade):
    rates = {
        "basic": 1200,
        "standard": 1800,
        "premium": 2500
    }

    rate = rates.get(material_grade.lower(), 1500)
    total_cost = area * rate

    return {
        "rate_per_sqft": rate,
        "total_cost": total_cost
    }
