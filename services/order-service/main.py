from fastapi import FastAPI

app = FastAPI(title="Order Service - KantinKampus")


@app.get("/")
def root():
    return {"service": "order-service", "message": "Service B aktif"}


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "order-service"}