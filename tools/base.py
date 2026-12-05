"""Shared base class for all FeedMCP Dify tools."""

from __future__ import annotations

import json
from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.client import FeedMCPClient, FeedMCPError


class FeedMCPTool(Tool):
    transport = None
    endpoint_id: str = ""
    param_keys: tuple[str, ...] = ()

    def client(self) -> FeedMCPClient:
        api_key = ""
        if getattr(self, "runtime", None) and getattr(self.runtime, "credentials", None):
            api_key = str(self.runtime.credentials.get("api_key", ""))
        return FeedMCPClient(api_key, transport=self.transport)

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        params = {k: tool_parameters.get(k) for k in self.param_keys if tool_parameters.get(k) not in (None, "")}
        max_price = tool_parameters.get("max_price")
        try:
            res = self.client().call(
                self.endpoint_id,
                params,
                max_price=str(max_price) if max_price not in (None, "") else None,
            )
        except FeedMCPError as exc:
            yield self.create_text_message(f"FeedMCP error ({exc.code or exc.status_code}): {exc}")
            return
        yield self.create_json_message(res)
        yield self.create_text_message(json.dumps(res, ensure_ascii=False))
