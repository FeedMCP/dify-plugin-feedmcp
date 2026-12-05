from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.client import FeedMCPClient, FeedMCPError


class FeedMCPProvider(ToolProvider):
    transport = None

    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str(credentials.get("api_key", "")).strip()
        if not api_key:
            raise ToolProviderCredentialValidationError("FeedMCP API key is required.")
        try:
            FeedMCPClient(api_key, transport=self.transport).account()
        except FeedMCPError as exc:
            raise ToolProviderCredentialValidationError(str(exc)) from None
