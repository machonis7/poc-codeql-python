"""Unit tests for clean baseline Python handler."""

import unittest

from app.handler import parse_order_payload


class TestHandler(unittest.TestCase):
    def test_valid_payload(self) -> None:
        result = parse_order_payload('{"order_id": "ORD-1", "amount": 42.5}')
        self.assertEqual(result, {"order_id": "ORD-1", "amount": 42.5})


if __name__ == "__main__":
    unittest.main()
