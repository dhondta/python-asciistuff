#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""Cowsay class tests.

"""
from asciistuff import *
from asciistuff.cowsay.cowacter import draw, UNSAFE_COWACTERS
from unittest import TestCase


TEXT         = "Text"
BAD_COWACTER = "does_not_exist"


class TestCowsay(TestCase):
    def test_cowsay_cowacter_setting(self):
        # cowsay object with default options
        c = Cowsay(TEXT)
        self.assertRaises(ValueError, Cowsay, "")
        # text and width
        for i in range(1, 80):
            if i < 25:
                self.assertRaises(ValueError, Cowsay, TEXT, i, "default")
            else:
                Cowsay(TEXT, i, "default")
        # setting a bad font
        try:
            c.cowacter = BAD_COWACTER
            failed = True
        except ValueError:
            failed = False
        self.assertFalse(failed)
        # refactor the cowsay by choosing a new cowacter
        c.refactor()
        # reset the text (also checks that the current cowacter still suits)
        c.text = TEXT
    
    def test_cowsay_parameters(self):
        # automatic cowacter selection when bad one is given
        self.assertRaises(ValueError, Cowsay, TEXT, 20, BAD_COWACTER)
        c = Cowsay(TEXT, 20, "default", True)
        c = Cowsay(TEXT, 20, BAD_COWACTER, True)
        c = Cowsay(TEXT, 20, BAD_COWACTER, True, cowacterset=[BAD_COWACTER] + COWACTERS)
    
    def test_cowsay_cowacterset(self):
        self.assertRaises(ValueError, Cowsay, TEXT, 50, "default", True, [BAD_COWACTER])
        self.assertRaises(ValueError, Cowsay, TEXT, 50, "default", True, [])
    
    def test_cowsay_line_breaks(self):
        lines = str(Cowsay("first\nsecond", 80, "default")).splitlines()
        self.assertIn("first", lines[1])
        self.assertIn("second", lines[2])
    
    def test_cowsay_characters(self):
        for name in COWACTERS:
            self.assertRegex(name, r"^[a-z]+$")
            for options in [{}, {'eyes': "dead", 'thoughts': True, 'tongue': True}]:
                s = draw(name, TEXT, **options)
                # every placeholder shall be replaced
                self.assertNotRegex(s, r"\{[a-z]+\}")
                self.assertTrue(s.isascii())
                self.assertNotIn("\t", s)
        self.assertRaises(ValueError, draw, BAD_COWACTER, TEXT)
    
    def test_cowsay_options(self):
        self.assertIn("(^^)", str(Cowsay(TEXT, 80, "default", eyes="happy")))
        self.assertIn("(><)", str(Cowsay(TEXT, 80, "default", eyes="><")))
        self.assertRaises(ValueError, Cowsay, TEXT, eyes="does_not_exist")
        self.assertRaises(TypeError, Cowsay, TEXT, does_not_exist=True)
        self.assertIn(" U ", str(Cowsay(TEXT, 80, "default", tongue=True)))
        # bubble shape
        first = lambda n, **kw: [l[0] for l in str(Cowsay("\n".join("abc"[:n]), 80, "default", **kw)).splitlines()[1:n+1]]
        self.assertEqual(first(1), ["<"])
        self.assertEqual(first(3), ["/", "|", "\\"])
        self.assertEqual(first(3, thoughts=True), ["("] * 3)
    
    def test_cowsay_random_choice(self):
        # unsafe characters are available by name, but not randomly chosen unless explicitly requested
        for name in UNSAFE_COWACTERS:
            self.assertEqual(Cowsay(TEXT, 80, name).cowacter, name)
            self.assertEqual(Cowsay(TEXT, 80, cowacterset=[name]).cowacter, name)
        c = Cowsay(TEXT, 80)
        for _ in range(500):
            c.refactor()
            self.assertNotIn(c.cowacter, UNSAFE_COWACTERS)
