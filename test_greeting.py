import unittest

from greeting import greet


class GreetingTests(unittest.TestCase):
    def test_named_greeting(self):
        self.assertEqual(greet("  Flowdesk  "), "Hello, Flowdesk!")

    def test_default_greeting(self):
        self.assertEqual(greet("  "), "Hello, world!")
