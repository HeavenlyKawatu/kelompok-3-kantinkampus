from fastapi import Depends, FastAPI
from errors import register_error_handlers
from observability import setup_observability
from security import require_admin

app = FastAPI(title="Menu Service - KantinKampus")
register_error_handlers(app)
logger = setup_observability(app, "menu-service")


@app.get("/")
def root():
    return {"service": "menu-service", "message": "Service A aktif"}


@app.get("/health")
def health_check():
    logger.info("Endpoint /health dipanggil")
    return {"status": "healthy", "service": "menu-service"}


# Endpoint terproteksi khusus admin (siap diisi logika database oleh Orang 1)
@app.post("/menus", status_code=201)
def create_menu_placeholder(admin_user: dict = Depends(require_admin)):
    return {
        "message": "Akses admin diterima untuk menambah menu",
        "admin": admin_user["username"],
    }