from fastapi import FastAPI

app = FastAPI(
    title="Shipmnts API",
    version="1.0.0"
)

@app.get("/health")
def healthCheck():
    return {"status": "ok"}