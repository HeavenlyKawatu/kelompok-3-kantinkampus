from fastapi import FastAPI

app = FastAPI(title="Menu Service - KantinKampus")


@app.get("/")
def root():
    return {"service": "menu-service", "message": "Service A aktif"}


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "menu-service"}