from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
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

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(countries.router)
