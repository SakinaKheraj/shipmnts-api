from fastapi import FastAPI
from app.routers import customer

app = FastAPI(
    title="Shipmnts API",
    version="1.0.0"
)

@app.get("/customer")
def createCustomer():
    return customer

@app.get("/health")
def healthCheck():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)