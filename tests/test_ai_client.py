import unittest
from unittest.mock import Mock

import requests

from ai_client import OpenRouterClient, OpenRouterError


class OpenRouterClientTests(unittest.TestCase):
    def setUp(self):
        self.session = Mock()
        self.client = OpenRouterClient(
            api_key="test-key",
            model="openrouter/auto",
            session=self.session,
        )

    def test_returns_assistant_text(self):
        response = Mock()
        response.json.return_value = {
            "choices": [{"message": {"content": "  Hello  "}}]
        }
        self.session.post.return_value = response

        self.assertEqual(self.client.ask("Hi"), "Hello")
        response.raise_for_status.assert_called_once()

    def test_rejects_empty_prompt(self):
        with self.assertRaises(OpenRouterError):
            self.client.ask("  ")

    def test_maps_unauthorized_response_to_safe_error(self):
        response = Mock()
        response.status_code = 401
        error = requests.HTTPError(response=response)
        self.session.post.return_value.raise_for_status.side_effect = error

        with self.assertRaisesRegex(OpenRouterError, "کلید OpenRouter"):
            self.client.ask("Hi")

    def test_maps_timeout_to_safe_error(self):
        self.session.post.side_effect = requests.Timeout()
        with self.assertRaisesRegex(OpenRouterError, "بیش از حد طول کشید"):
            self.client.ask("Hi")

    def test_rejects_malformed_completion(self):
        response = Mock()
        response.json.return_value = {"choices": []}
        self.session.post.return_value = response

        with self.assertRaises(OpenRouterError):
            self.client.ask("Hi")


if __name__ == "__main__":
    unittest.main()
