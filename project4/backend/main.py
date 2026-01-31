from fastapi import FastAPI
from pydantic import BaseModel
from cost_estimator import estimate_cost
from scheduler import generate_schedule
from resource_planner import plan_resources

app = FastAPI(title="BuildWise API")

class ProjectInput(BaseModel):
    project_type: str
    area_sqft: float
    material_grade: str
    location: str

@app.post("/generate-plan")
def generate_plan(data: ProjectInput):
    cost = estimate_cost(data.area_sqft, data.material_grade)
    schedule = generate_schedule(data.area_sqft)
    resources = plan_resources(data.area_sqft)

    return {
        "cost_estimate": cost,
        "schedule": schedule,
        "resources": resources
    }
