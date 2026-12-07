import os
import httpx
from fastapi import Depends, FastAPI, HTTPException, status
from errors import register_error_handlers
from observability import get_traced_headers, setup_observability
from security import (
    LoginRequest,
    TokenResponse,
    authenticate_user,
    create_access_token,
    get_current_user,
    require_admin,
)

app = FastAPI(title="Order Service - KantinKampus")
register_error_handlers(app)
logger = setup_observability(app, "order-service")

MENU_SERVICE_URL = os.getenv("MENU_SERVICE_URL", "http://menu-service:8000")


@app.get("/")
def root():
    return {"service": "order-service", "message": "Service B aktif"}


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "order-service"}


@app.post("/auth/login", response_model=TokenResponse)
def login(payload: LoginRequest):
    user = authenticate_user(payload.username, payload.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username atau password salah.",
        )
    token = create_access_token(username=user["username"], role=user["role"])
    return TokenResponse(access_token=token, role=user["role"])


# Endpoint terproteksi + panggilan lintas service B -> A (siap dilanjutkan Orang 2)
@app.post("/orders", status_code=201)
async def create_order_placeholder(current_user: dict = Depends(get_current_user)):
    logger.info("Memeriksa ketersediaan menu ke menu-service")
    async with httpx.AsyncClient(timeout=5.0) as client:
        menu_res = await client.get(
            f"{MENU_SERVICE_URL}/health", headers=get_traced_headers()
        )
    return {
        "message": "Akses diterima dan panggilan ke menu-service berhasil",
        "user": current_user["username"],
        "role": current_user["role"],
        "menu_service_status": menu_res.json(),
    }

@app.patch("/orders/{order_id}/status")
def update_order_status_placeholder(
    order_id: int, admin_user: dict = Depends(require_admin)
):
    return {
        "message": f"Status pesanan #{order_id} berhasil diubah oleh admin",
        "admin": admin_user["username"],
    }