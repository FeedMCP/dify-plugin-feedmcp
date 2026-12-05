import json
from collections.abc import Generator
from typing import Any

from dify_plugin.entities.tool import ToolInvokeMessage

from tools.base import FeedMCPTool
from tools.client import FeedMCPError


class CallEndpointTool(FeedMCPTool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        endpoint = str(tool_parameters.get("endpoint", "")).strip()
        raw_params = tool_parameters.get("params_json") or "{}"
        max_price = tool_parameters.get("max_price")
        if not endpoint:
            yield self.create_text_message("endpoint is required.")
            return
        try:
            params = json.loads(raw_params) if isinstance(raw_params, str) else dict(raw_params)
            if not isinstance(params, dict):
                raise ValueError("params_json must decode to a JSON object")
        except Exception as exc:
            yield self.create_text_message(f"Invalid params_json: {exc}. Nothing was charged.")
            return
        try:
            res = self.client().call(
                endpoint,
                params,
                max_price=str(max_price) if max_price not in (None, "") else None,
            )
        except FeedMCPError as exc:
            yield self.create_text_message(f"FeedMCP error ({exc.code or exc.status_code}): {exc}")
            return
        yield self.create_json_message(res)
        yield self.create_text_message(json.dumps(res, ensure_ascii=False))
