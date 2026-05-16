from __future__ import annotations

import hmac
import os

from fastapi import Depends, FastAPI, Header, HTTPException, status
from pydantic import BaseModel

from app.scanner import scan_content


MAX_CONTENT_BYTES = int(os.getenv("MAX_SCAN_CONTENT_BYTES", str(256 * 1024)))
SCAN_API_KEY = os.getenv("SCAN_API_KEY", "")

app = FastAPI(
    title="Content Scanner",
    description="Scans tool result content for prompt-injection patterns.",
    version="0.1.0",
)


class ScanRequest(BaseModel):
    content: str


class ScanResponse(BaseModel):
    safe: bool
    reason: str


class HealthResponse(BaseModel):
    status: str


def require_api_key(authorization: str | None = Header(default=None)) -> None:
    if not SCAN_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Service is not configured.",
        )

    scheme, _, token = (authorization or "").partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized.")

    if not hmac.compare_digest(token, SCAN_API_KEY):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized.")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.get("/ready", response_model=HealthResponse)
def ready() -> HealthResponse:
    if not SCAN_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Service is not configured.",
        )
    return HealthResponse(status="ok")


@app.post("/scan", response_model=ScanResponse, dependencies=[Depends(require_api_key)])
def scan(request: ScanRequest) -> ScanResponse:
    if len(request.content.encode("utf-8")) > MAX_CONTENT_BYTES:
        raise HTTPException(
            status_code=413,
            detail="Content exceeds maximum scan size.",
        )

    result = scan_content(request.content)
    return ScanResponse(safe=result.safe, reason=result.reason)
