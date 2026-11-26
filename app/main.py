from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routes.health import router as health_router
from app.api.routes.predict import router as predict_router

app = FastAPI(title="RoadGuard Lite API", version="0.1.0",
              description="Backend for visual road-damage detection.")
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins,
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(health_router, prefix="/api/v1", tags=["Health"])
app.include_router(predict_router, prefix="/api/v1", tags=["Prediction"])

@app.get("/")
def root():
    return {"project": "RoadGuard Lite", "status": "running", "docs": "/docs"}
