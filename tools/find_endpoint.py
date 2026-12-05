import json
from collections.abc import Generator
from typing import Any

from dify_plugin.entities.tool import ToolInvokeMessage

from tools.base import FeedMCPTool
from tools.client import FeedMCPError


class FindEndpointTool(FeedMCPTool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        query = str(tool_parameters.get("query", "")).strip()
        if not query:
            yield self.create_text_message("query is required.")
            return
        try:
            res = self.client().find(query)
        except FeedMCPError as exc:
            yield self.create_text_message(f"FeedMCP error: {exc}")
            return
        yield self.create_json_message(res)
        yield self.create_text_message(json.dumps(res, ensure_ascii=False))
