"""FastAPI application entry point."""

import logging
import random

from fastapi import FastAPI
from fastapi.responses import JSONResponse

logger = logging.getLogger("payment.sample")
SIMULATED_ERRORS = (
    ("PAY-DB-001", "Database connection timed out while loading payment details."),
    ("PAY-GW-002", "Payment gateway did not respond before the request deadline."),
    ("PAY-AUTH-003", "Payment authorization service returned an unexpected response."),
    ("PAY-LIMIT-004", "Payment request rate limit exceeded."),
    ("PAY-LEDGER-005", "Unable to write the payment record to the ledger."),
)

app = FastAPI(
    title="Sample Payment Service",
    description="A small demo service for deployment and health-check testing.",
    version="0.1.0",
)


@app.get("/health", tags=["operations"])
@app.get("/healthcheck", tags=["operations"], include_in_schema=False)
async def health() -> dict[str, str]:
    """Return process health without touching external dependencies."""
    return {"status": "ok"}


@app.get("/trigger-error", tags=["demo"])
async def trigger_error() -> JSONResponse:
    """Return a simulated server error with a randomly selected code and message."""
    error_code, message = random.choice(SIMULATED_ERRORS)
    logger.error("Simulated payment failure code=%s message=%s", error_code, message)
    return JSONResponse(
        status_code=500,
        content={"error": {"code": error_code, "message": message}},
    )
