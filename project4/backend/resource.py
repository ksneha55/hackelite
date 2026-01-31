def plan_resources(area):
    labor = int(area / 100)
    cement_bags = int(area * 0.4)
    steel_tons = round(area * 0.005, 2)

    return {
        "labor_required": labor,
        "cement_bags": cement_bags,
        "steel_tons": steel_tons
    }
