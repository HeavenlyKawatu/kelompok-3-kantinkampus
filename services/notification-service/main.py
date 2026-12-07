from fastapi import FastAPI

app = FastAPI(title="Notification Service - KantinKampus")


@app.get("/")
def root():
    return {"service": "notification-service", "message": "Service C aktif"}


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "notification-service"}