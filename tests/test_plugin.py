import importlib
import inspect
import pathlib
import re
import unittest

import httpx
import yaml

from tools.client import FeedMCPClient, FeedMCPError, endpoint_to_path

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestDifyPluginFeedMCP(unittest.TestCase):
    def test_manifest_and_provider_yaml_valid(self) -> None:
        manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8"))
        self.assertEqual(manifest["type"], "plugin")
        self.assertEqual(manifest["author"], "feedmcp")
        self.assertEqual(manifest["name"], "feedmcp")
        self.assertTrue(manifest.get("contact"), "manifest.yaml must declare contact")
        self.assertIn("api.feedmcp.com", (manifest.get("network") or {}).get("domains", []))
        self.assertTrue((ROOT / "_assets" / manifest["icon"]).exists())
        self.assertTrue((ROOT / manifest["privacy"]).exists())

        readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"[\u4e00-\u9fff]", readme_text), "README.md must not contain CJK characters")

        provider = yaml.safe_load((ROOT / "provider" / "feedmcp.yaml").read_text(encoding="utf-8"))
        self.assertEqual(provider["identity"]["name"], "feedmcp")
        self.assertGreaterEqual(len(provider["tools"]), 38)
        self.assertEqual(manifest["label"], provider["identity"]["label"])
        self.assertEqual(manifest["tags"], provider["identity"]["tags"])
        for tool_rel in provider["tools"]:
            tool_path = ROOT / tool_rel
            self.assertTrue(tool_path.exists(), f"missing {tool_rel}")
            tool_doc = yaml.safe_load(tool_path.read_text(encoding="utf-8"))
            py_rel = tool_doc["extra"]["python"]["source"]
            self.assertTrue((ROOT / py_rel).exists(), f"missing {py_rel}")

    def test_no_hardcoded_prices_or_endpoint_counts(self) -> None:
        """Prices and endpoint counts change on the server; only the $0.10 sign-up credit may be stated."""
        files = [ROOT / "manifest.yaml", ROOT / "README.md", ROOT / "provider" / "feedmcp.yaml"]
        files += sorted((ROOT / "readme").glob("*.md")) + sorted((ROOT / "tools").glob("*.yaml"))
        for path in files:
            text = path.read_text(encoding="utf-8")
            prices = [p for p in re.findall(r"\$\s*(\d+(?:\.\d+)?)", text) if p != "0.10"]
            self.assertEqual(prices, [], f"{path.name} states a price")
            counts = re.findall(r"\d+\+?[ -](?:FeedMCP )?endpoints?\b|\d+\+?\s*个(?!平台)[^，。；、\n]{0,12}接口", text)
            self.assertEqual(counts, [], f"{path.name} states an endpoint count")

    def test_user_agent_matches_manifest_version(self) -> None:
        manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8"))
        headers = FeedMCPClient("")._headers()
        self.assertEqual(headers["User-Agent"], f"dify-plugin-feedmcp/{manifest['version']}")

    def test_each_tool_module_exposes_exactly_one_tool_subclass(self) -> None:
        try:
            from dify_plugin import Tool
        except ImportError:
            self.skipTest("dify_plugin not installed in test env")
        provider = yaml.safe_load((ROOT / "provider" / "feedmcp.yaml").read_text(encoding="utf-8"))
        for tool_rel in provider["tools"]:
            tool_doc = yaml.safe_load((ROOT / tool_rel).read_text(encoding="utf-8"))
            py_rel = tool_doc["extra"]["python"]["source"]
            mod_name = py_rel[:-3].replace("/", ".")
            mod = importlib.import_module(mod_name)
            subclasses = [
                obj
                for obj in vars(mod).values()
                if inspect.isclass(obj) and issubclass(obj, Tool) and obj is not Tool
            ]
            self.assertEqual(len(subclasses), 1, f"{py_rel} must define/expose exactly 1 Tool subclass, found {subclasses}")

    def test_client_paths_headers_and_errors(self) -> None:
        self.assertEqual(endpoint_to_path("xiaohongshu.notes.search"), "/v1/xiaohongshu/notes/search")
        captured: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            captured.append(request)
            if request.url.path == "/v1/me":
                return httpx.Response(200, json={"user": {"balance": "0.10"}})
            if request.url.path == "/v1/wechat_mp/articles/stats":
                return httpx.Response(200, json={"code": "ok", "data": {"item": {"reads": 12000}}})
            return httpx.Response(401, json={"error": {"code": "unauthorized", "message": "Bad key"}})

        client = FeedMCPClient("fmk_test_key", transport=httpx.MockTransport(handler))
        self.assertEqual(client.account()["user"]["balance"], "0.10")
        res = client.call("wechat_mp.articles.stats", {"url": "https://mp.weixin.qq.com/s/abc"}, max_price="0.05")
        self.assertEqual(res["data"]["item"]["reads"], 12000)
        self.assertEqual(captured[-1].headers["authorization"], "Bearer fmk_test_key")
        self.assertEqual(captured[-1].headers["x-max-price"], "0.05")

        with self.assertRaises(FeedMCPError) as ctx:
            client.call("douyin.trends.list")
        self.assertEqual(ctx.exception.status_code, 401)

    def test_network_failures_become_readable_errors(self) -> None:
        def refuse(request: httpx.Request) -> httpx.Response:
            raise httpx.ConnectError("refused", request=request)

        with self.assertRaises(FeedMCPError) as ctx:
            FeedMCPClient("fmk_test_key", transport=httpx.MockTransport(refuse)).account()
        self.assertEqual(ctx.exception.code, "network_error")
        self.assertIn("api.feedmcp.com", str(ctx.exception))

    def test_tool_params_match_live_catalog(self) -> None:
        catalog = {e["id"]: e for e in FeedMCPClient("")._get("/v1/catalog")["endpoints"]}
        provider = yaml.safe_load((ROOT / "provider" / "feedmcp.yaml").read_text(encoding="utf-8"))
        for tool_rel in provider["tools"]:
            source = (ROOT / tool_rel).with_suffix(".py").read_text(encoding="utf-8")
            endpoint = re.search(r"endpoint_id = '([^']+)'", source)
            if not endpoint:
                continue
            self.assertIn(endpoint[1], catalog, tool_rel)
            known = {p["name"]: bool(p.get("required")) for p in catalog[endpoint[1]]["params"]}
            tool = yaml.safe_load((ROOT / tool_rel).read_text(encoding="utf-8"))
            for param in tool["parameters"]:
                self.assertIn(param["name"], known, f"{tool_rel}: {param['name']}")
            needed = {name for name, required in known.items() if required}
            declared = {p["name"] for p in tool["parameters"] if p["required"]}
            self.assertLessEqual(needed, declared, tool_rel)

    def test_live_free_find(self) -> None:
        res = FeedMCPClient("").find("wechat")
        self.assertIn("items", res)
        self.assertGreater(len(res["items"]), 0)


if __name__ == "__main__":
    unittest.main()
