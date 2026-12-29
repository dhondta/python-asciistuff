#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""Quote class tests.

"""
from asciistuff import *
from unittest import TestCase


TEXT = "Text"


class TestQuote(TestCase):
    def test_quote_setting(self):
        Quote(TEXT).text
        Quote(TEXT, None)
        self.assertRaises(ValueError, Quote, TEXT, "john", 1)
        self.assertRaises(ValueError, Quote, TEXT, "john", 80, .8)
        self.assertRaises(ValueError, Quote, TEXT, "john", 80, -.1)
    
    def test_quote_with_cowsay(self):
        Quote(TEXT, cowsay="random")
        Quote(TEXT, cowsay="default")
        self.assertRaises(ValueError, Quote, TEXT, None, 80, .1, "BAD")
        Quote(TEXT, cowsay=["default", {'thoughts': True}])
        self.assertRaises(ValueError, Quote, TEXT, None, 80, .1, {"test": []})
    
    def test_quote_layout(self):
        plain = lambda q: repr(q).splitlines()
        self.assertEqual(plain(Quote("This is a nice quote", "me")), ['"This is a nice quote",', " " * 21 + "me"])
        lines = plain(Quote("word " * 30, "me", 60, 0))
        self.assertEqual(max(map(len, lines[:-1])), len(lines[-1]))
        # escape codes do not count in the width
        for i in range(1, 60):
            Quote("x" * i, "me", 40, 0)
        self.assertEqual(Quote.wrap("a b", 1), "a\nb")
        # the author is on its own line
        lines = plain(Quote(TEXT, "me", cowsay="default"))
        self.assertIn('"Text",', lines[1])
        self.assertIn("me", lines[2])
