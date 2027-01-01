from fastapi import FastAPI

app = FastAPI(title="TriageDesk API")


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return service liveness status."""
    return {"status": "ok"}
