from fastapi import FastAPI
from app.api.routes import countries, health

app = FastAPI(
    title="Atlas - Country Data Platform",
    description="API for exploring country information and geographic data.",
    version="1.0.0",
    telemetry={
        "tracing": False,
        "metrics": False,
        "logs": False,
    },
)

app.include_router(health.router)
app.include_router(countries.router)