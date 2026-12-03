"""Unit tests for clean baseline modules (ignored by CodeQL via paths-ignore)."""

import unittest

from app.db import get_user_by_id, init_db
from app.utils import calculate_discount


class TestAppBaseline(unittest.TestCase):
    def test_get_user_by_id(self) -> None:
        conn = init_db(":memory:")
        user = get_user_by_id(conn, 1)
        self.assertEqual(user, (1, "alice", "admin"))
        self.assertIsNone(get_user_by_id(conn, 999))

    def test_calculate_discount(self) -> None:
        self.assertEqual(calculate_discount(100.0, "gold"), 20.0)
        self.assertEqual(calculate_discount(100.0, "unknown"), 0.0)
        self.assertEqual(calculate_discount(-10.0, "gold"), 0.0)


if __name__ == "__main__":
    unittest.main()
