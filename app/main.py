from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(title="Multi-Agent Marketing & Contract API", version="1.0.0")
app.include_router(router, prefix="/api/v1")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
