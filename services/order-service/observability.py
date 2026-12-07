import json
import logging
import os
import uuid
from contextvars import ContextVar
from datetime import datetime, timezone

from fastapi import FastAPI, Request
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

correlation_id_var: ContextVar[str] = ContextVar("correlation_id", default="-")


def get_correlation_id() -> str:
    return correlation_id_var.get()


class JsonLogFormatter(logging.Formatter):
    def __init__(self, service_name: str):
        super().__init__()
        self.service_name = service_name

    def format(self, record: logging.LogRecord) -> str:
        log_data = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "service": self.service_name,
            "correlation_id": get_correlation_id(),
            "message": record.getMessage(),
        }
        return json.dumps(log_data)


def setup_observability(app: FastAPI, service_name: str) -> logging.Logger:
    # 1. Konfigurasi Log Terstruktur (JSON)
    logger = logging.getLogger(service_name)
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    handler = logging.StreamHandler()
    handler.setFormatter(JsonLogFormatter(service_name))
    logger.addHandler(handler)
    logger.propagate = False

    # 2. Konfigurasi OpenTelemetry Tracing ke Jaeger
    otlp_endpoint = os.getenv(
        "OTEL_EXPORTER_OTLP_ENDPOINT", "http://jaeger:4318/v1/traces"
    )
    resource = Resource.create({"service.name": service_name})
    provider = TracerProvider(resource=resource)
    if os.getenv("TESTING") != "true":
        exporter = OTLPSpanExporter(endpoint=otlp_endpoint)
        provider.add_span_processor(BatchSpanProcessor(exporter))
    trace.set_tracer_provider(provider)

    FastAPIInstrumentor.instrument_app(app)
    HTTPXClientInstrumentor().instrument()

    # 3. Middleware Correlation ID (baca header masuk atau buat UUID baru)
    @app.middleware("http")
    async def correlation_id_middleware(request: Request, call_next):
        cid = request.headers.get("X-Correlation-ID") or str(uuid.uuid4())
        token = correlation_id_var.set(cid)
        logger.info(f"Incoming {request.method} {request.url.path}")
        try:
            response = await call_next(request)
            response.headers["X-Correlation-ID"] = cid
            logger.info(
                f"Completed {request.method} {request.url.path} -> {response.status_code}"
            )
            return response
        finally:
            correlation_id_var.reset(token)

    return logger


def get_traced_headers() -> dict[str, str]:
    return {"X-Correlation-ID": get_correlation_id()}