from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

PROBLEM_TYPES = {
    400: ("bad-request", "Bad Request"),
    401: ("unauthorized", "Unauthorized"),
    403: ("forbidden", "Forbidden"),
    404: ("not-found", "Not Found"),
    422: ("validation-error", "Unprocessable Entity"),
    500: ("internal-server-error", "Internal Server Error"),
    503: ("service-unavailable", "Service Unavailable"),
}


def build_problem_response(
    request: Request, status_code: int, detail: str
) -> JSONResponse:
    slug, title = PROBLEM_TYPES.get(
        status_code, ("http-error", "HTTP Error")
    )
    body = {
        "type": f"https://kantinkampus.local/errors/{slug}",
        "title": title,
        "status": status_code,
        "detail": detail,
        "instance": str(request.url.path),
    }
    return JSONResponse(
        status_code=status_code,
        content=body,
        media_type="application/problem+json",
    )


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(
        request: Request, exc: StarletteHTTPException
    ) -> JSONResponse:
        return build_problem_response(request, exc.status_code, str(exc.detail))

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        first_error = exc.errors()[0] if exc.errors() else {}
        field = ".".join(str(loc) for loc in first_error.get("loc", []))
        msg = first_error.get("msg", "Data input tidak sesuai format.")
        detail = f"Validasi gagal pada '{field}': {msg}" if field else msg
        return build_problem_response(
            request, status.HTTP_422_UNPROCESSABLE_ENTITY, detail
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        return build_problem_response(
            request,
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "Terjadi kesalahan internal pada server.",
        )