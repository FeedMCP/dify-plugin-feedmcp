"""HTTP client for FeedMCP REST API used by all Dify tools."""

from __future__ import annotations

from typing import Any

import httpx

DEFAULT_BASE_URL = "https://api.feedmcp.com"
DEFAULT_TIMEOUT = 60.0


class FeedMCPError(RuntimeError):
    def __init__(self, message: str, *, status_code: int | None = None, code: str | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.code = code


def endpoint_to_path(endpoint: str) -> str:
    cleaned = endpoint.strip().strip("/")
    if not cleaned:
        raise ValueError("endpoint must not be empty")
    if cleaned.startswith("v1/"):
        return f"/{cleaned}"
    return "/v1/" + cleaned.replace(".", "/")


class FeedMCPClient:
    def __init__(
        self,
        api_key: str = "",
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.api_key = api_key.strip()
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._transport = transport

    def _headers(self, *, require_auth: bool = False, max_price: str | None = None) -> dict[str, str]:
        headers = {
            "Accept": "application/json",
            "User-Agent": "dify-plugin-feedmcp/0.1.4",
        }
        if self.api_key:
            headers["Authorization"] = (
                self.api_key if self.api_key.startswith("Bearer ") else f"Bearer {self.api_key}"
            )
        elif require_auth:
            raise FeedMCPError("Missing FeedMCP API key.", status_code=401, code="missing_api_key")
        if max_price:
            headers["X-Max-Price"] = str(max_price)
        return headers

    def _get(
        self,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        require_auth: bool = False,
        max_price: str | None = None,
    ) -> dict[str, Any]:
        clean = {k: v for k, v in (params or {}).items() if v is not None and v != ""}
        headers = self._headers(require_auth=require_auth, max_price=max_price)
        try:
            with httpx.Client(base_url=self.base_url, timeout=self.timeout, transport=self._transport) as client:
                resp = client.get(path, params=clean, headers=headers)
        except httpx.TimeoutException:
            raise FeedMCPError("FeedMCP did not answer in time. Try again.", code="timeout") from None
        except httpx.HTTPError:
            raise FeedMCPError(
                f"Could not reach {self.base_url}. If you self-host Dify, allow outbound HTTPS to it.",
                code="network_error",
            ) from None
        try:
            body = resp.json()
        except Exception:
            body = {"message": resp.text}
        if resp.is_error:
            err = body.get("error") if isinstance(body, dict) and isinstance(body.get("error"), dict) else body
            code = err.get("code") if isinstance(err, dict) else None
            msg = (err.get("message") if isinstance(err, dict) else None) or f"FeedMCP HTTP {resp.status_code}"
            raise FeedMCPError(msg, status_code=resp.status_code, code=code)
        return body if isinstance(body, dict) else {"data": body}

    def account(self) -> dict[str, Any]:
        return self._get("/v1/me", require_auth=True)

    def find(self, query: str) -> dict[str, Any]:
        return self._get("/v1/catalog/search", params={"q": query}, require_auth=False)

    def call(
        self,
        endpoint: str,
        params: dict[str, Any] | None = None,
        *,
        max_price: str | None = None,
    ) -> dict[str, Any]:
        return self._get(
            endpoint_to_path(endpoint),
            params=params,
            require_auth=True,
            max_price=max_price,
        )
