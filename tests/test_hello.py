"""src/hello.py 的单元测试。"""

import unittest

from src.hello import build_greeting


class TestGreeting(unittest.TestCase):
    def test_custom_name(self) -> None:
        result = build_greeting("Alice")
        self.assertIn("你好，Alice！", result)
        self.assertIn("my-first-repo", result)

    def test_blank_name_falls_back_to_default(self) -> None:
        result = build_greeting("   ")
        self.assertIn("你好，GitHub！", result)


if __name__ == "__main__":
    unittest.main()
