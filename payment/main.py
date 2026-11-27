"""FastAPI application entry point."""

import logging
import random

from fastapi import FastAPI, HTTPException
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_prefix="", case_sensitive=False)

    trigger_error_probability: float = Field(default=0.5, ge=0.0, le=1.0)


settings = Settings()
logger = logging.getLogger("payment.sample")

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


@app.post("/trigger-error", tags=["demo"])
async def trigger_error() -> dict[str, str]:
    """Randomly emit a simulated application error for deployment investigations."""
    if random.random() < settings.trigger_error_probability:
        logger.error(
            "Simulated application failure from /trigger-error: "
            "database connection timeout"
        )
        raise HTTPException(
            status_code=500,
            detail="Simulated application error. Check the application logs for details.",
        )

    logger.info("/trigger-error completed without an error")
    return {"status": "ok", "message": "No simulated error occurred this time."}
