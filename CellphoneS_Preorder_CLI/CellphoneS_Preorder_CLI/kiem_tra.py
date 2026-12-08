"""Kiểm thử độc lập cho CellphoneS Pre-order CLI."""

import subprocess
import sys
import unittest

from dat_coc import PreorderList, make_list


class TestPreorderList(unittest.TestCase):
    def setUp(self):
        self.items = make_list()

    def codes(self):
        result = []
        node = self.items.head
        while node:
            result.append(node.ma_khach)
            node = node.next
        return result

    def test_initial_and_append(self):
        self.assertEqual(self.codes(), ["KH101", "KH102", "KH103", "KH104", "KH105"])
        self.assertEqual(self.items.append("KH106"), 6)
        self.assertEqual(self.items.tail.ma_khach, "KH106")
        self.assertIsNone(self.items.tail.next)

    def test_insert_boundaries_and_middle(self):
        self.assertTrue(self.items.insert_at(1, "KH110"))
        self.assertEqual(self.items.head.ma_khach, "KH110")
        self.assertTrue(self.items.insert_at(4, "KH111"))
        self.assertTrue(self.items.insert_at(len(self.items) + 1, "KH112"))
        self.assertEqual(self.items.tail.ma_khach, "KH112")
        self.assertEqual(self.codes(), ["KH110", "KH101", "KH102", "KH111", "KH103", "KH104", "KH105", "KH112"])

    def test_remove_boundaries_and_empty(self):
        self.assertEqual(self.items.remove_at(5), "KH105")
        self.assertEqual(self.items.tail.ma_khach, "KH104")
        self.assertEqual(self.items.remove_at(1), "KH101")
        while len(self.items):
            self.items.remove_at(1)
        self.assertIsNone(self.items.head)
        self.assertIsNone(self.items.tail)
        self.assertIsNone(self.items.remove_at(1))

    def test_invalid_and_duplicate(self):
        self.assertIsNone(self.items.append("BAD"))
        self.assertIsNone(self.items.append("KH101"))
        self.assertFalse(self.items.insert_at(0, "KH110"))
        self.assertFalse(self.items.insert_at(99, "KH110"))
        self.assertIsNone(self.items.get(0))
        self.assertEqual(len(self.items), 5)

    def test_page(self):
        self.assertEqual(self.items.page(4), ["4. KH104", "5. KH105"])
        self.assertEqual(self.items.page(1), ["1. KH101", "2. KH102", "3. KH103"])
        self.assertEqual(self.items.page(6), [])

    def test_cli(self):
        script = "1\n1\nx\n2\nkh106\n2\nbad\n3\nKH101\n3\nKH107\n0\n4\n99\n5\n"
        run = subprocess.run(
            [sys.executable, "main.py"],
            input=script,
            text=True,
            capture_output=True,
            timeout=5,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("Tổng: 5 khách", run.stdout)
        self.assertIn("Đã nhận cọc của KH106, vị trí 6.", run.stdout)
        self.assertIn("Mã khách không hợp lệ.", run.stdout)
        self.assertIn("Mã khách KH101 đã tồn tại.", run.stdout)
        self.assertIn("Lựa chọn không hợp lệ.", run.stdout)
        self.assertIn("Đã thoát chương trình.", run.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
