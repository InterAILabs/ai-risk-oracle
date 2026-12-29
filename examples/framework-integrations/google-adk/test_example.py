"""Offline callback contract tests; no live model, oracle or payment calls."""
import os
import unittest
from types import SimpleNamespace
from unittest.mock import patch

with patch.dict(os.environ, {"INTERAI_API_KEY": "offline-test"}):
    import example

class CallbackTests(unittest.TestCase):
    def test_decisions(self):
        for recommended, policy, allowed in [
            ("allow", "allow", True),
            ("allow", "block", False),
            ("review_required", "review_required", False),
            ("block", "block", False),
            ("unknown", "allow", False),
            (None, None, False),
        ]:
            with self.subTest(recommended=recommended, policy=policy):
                with patch.object(example, "verify_with_interai", return_value={
                    "recommended_action": recommended, "policy_result": policy
                }):
                    result = example.interai_before_tool(SimpleNamespace(name="release_vendor_payment"), {}, None)
                    if allowed:
                        self.assertIsNone(result)
                    else:
                        self.assertIs(result["executed"], False)

    def test_errors(self):
        for error in [TimeoutError(), ValueError(), example.requests.HTTPError()]:
            with self.subTest(error=type(error)):
                with patch.object(example, "verify_with_interai", side_effect=error):
                    self.assertIs(example.interai_before_tool(SimpleNamespace(name="release_vendor_payment"), {}, None)["executed"], False)

    def test_invalid_response(self):
        with patch.object(example, "verify_with_interai", return_value=[]):
            self.assertIs(example.interai_before_tool(SimpleNamespace(name="release_vendor_payment"), {}, None)["executed"], False)

    def test_vendor_in_request(self):
        with patch.object(example.requests, "post") as post:
            post.return_value.json.return_value = {}
            example.verify_with_interai("release_vendor_payment", {"amount_usd": 250, "vendor_id": "vendor-a"})
            action = post.call_args.kwargs["json"]["action"]
            self.assertEqual(action["vendor_id"], "vendor-a")
            self.assertEqual(action["amount_usd"], 250)

if __name__ == "__main__":
    unittest.main()
