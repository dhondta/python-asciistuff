#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""AsciiFile class tests.

"""
import os
import re
from asciistuff import *
from shutil import get_terminal_size
from unittest import TestCase


ASC = "test.asc"
BAD_SEC = "does-not-exist"


class TestAsciiFile(TestCase):
    @classmethod
    def setUpClass(cls):
        f = AsciiFile()
        f['title'] = Banner("TEST")
        f += {'quote': Quote("Test string", "John Doe")}
        f += "this shall go to 'main' section"
        f += ["this shall also go to 'main' section"]
        f.save(ASC)
    
    @classmethod
    def tearDownClass(cls):
        os.remove(ASC)
    
    def setUp(self):
        self.f = AsciiFile(ASC)
    
    def tearDown(self):
        delattr(self, "f")
    
    def test_ascii_file_format(self):
        self.assertIn('main', self.f.sections)
        self.assertIn('title', self.f.sections)
        self.assertIn('quote', self.f.sections)
        self.assertIn(".section: main", repr(self.f))
        self.assertIn(".section: title", repr(self.f))
        self.assertIn(".section: quote", repr(self.f))
        self.assertNotIn(".section: main", str(self.f))
        self.assertNotIn(".section: title", str(self.f))
        self.assertNotIn(".section: quote", str(self.f))
        self.assertIsNotNone(self.f.text)
        
    def test_ascii_file_sections(self):
        self.assertEqual(self.f.__sub__('quote'), self.f)
        self.assertEqual(self.f.__sub__(BAD_SEC), self.f)
        self.assertNotIn(".section: quote", repr(self.f))
        self.assertEqual(self.f.__add__({'quote[adjust=right]':
                                         Quote("Test string", "Joe")}), self.f)
        self.assertRaises(ValueError, self.f.__add__,
                          {'quote{adjust:right}': "test"})
        self.assertIsNone(self.f.__delitem__('quote'))
        self.assertRaises(KeyError, self.f.__delitem__, BAD_SEC)
        self.assertIsNone(self.f.get(BAD_SEC))
        self.assertRaises(KeyError, self.f.__getitem__, BAD_SEC)
        _ = self.f['main']
        self.assertEqual(len(_), 2)
        self.assertIsInstance(_[0], str)
        self.assertIsInstance(_[1], dict)
        self.assertIsInstance(self.f['title'][0], str)
        self.assertIsNone(self.f.__setitem__('title', Banner("TEST")))
        self.assertIsInstance(self.f['title'][0], Banner)
    
    def test_ascii_file_section_parameters(self):
        self.assertRaises(ValueError, self.f.__setitem__,
                          ['test', "BAD_PARAMS"], "TEST")
        p = {'adjust': "left"}
        self.assertIsNone(self.f.__setitem__(['test', p], "TEST"))
        self.assertIsNotNone(self.f.text)
        p['adjust'] = "BAD"
        self.assertRaises(ValueError, self.f.__setitem__, ['test', p], "TEST")
        p['adjust'] = "center"
        self.assertIsNone(self.f.__setitem__(['test', p], "TEST"))
        self.assertIsNotNone(self.f.text)
        p['bgcolor'] = "random"
        self.assertIsNone(self.f.__setitem__(['test', p], Quote("TEST")))
        self.assertIsNotNone(self.f.text)
        self.assertRaises(KeyError, self.f.param, BAD_SEC, 'test', "test")
        self.assertRaises(ValueError, self.f.param, 'test', 'test', "test")
        self.assertRaises(ValueError, self.f.param, 'test', 'fgcolor', "test")
        self.assertIsNone(self.f.param('test', 'fgcolor', "blue"))
        self.assertIsNone(self.f.param('test', 'bgcolor', "green"))
        self.assertIsNotNone(self.f.text)
        p['fgcolor'] = "lolcat"
        self.assertIsNone(self.f.__setitem__(['test', p], "TEST"))
        self.assertIsNotNone(self.f.text)
    
    def test_ascii_file_round_trip(self):
        self.addCleanup(os.remove, "round-trip.asc")
        f = AsciiFile()
        self.assertRaises(ValueError, f.save)
        f['My-title_1', {'adjust': "right", 'fgcolor': "lightred_ex"}] = "TEST\n\n"
        f['logo'] = "LOGO"
        f['quote', {'bgcolor': "blue"}] = Quote("Test string", "Joe")
        f.save("round-trip")
        self.assertEqual(f.path, "round-trip.asc")
        for _ in range(2):
            g = AsciiFile(f.path)
            self.assertEqual(list(g.sections), list(f.sections))
            self.assertEqual(repr(g), repr(f))
            self.assertEqual(str(g), str(f))
            g.save()
        f['bad name'] = "TEST"
        self.assertRaises(ValueError, f.save)
    
    def test_ascii_file_main_section(self):
        f = AsciiFile()
        f += "a"
        f += "b"
        self.assertEqual(f['main'][0], "a\nb")
        f['main'] = Quote("Test string", "Joe")
        f += "c"
        self.assertTrue(f['main'][0].endswith("\nc"))
        # bad format, nothing changes
        r = repr(f)
        self.assertRaises(ValueError, f.__add__, "d\n.section: test[adjust=bad]\ne")
        self.assertEqual(repr(f), r)
    
    def test_ascii_file_colors(self):
        codes = {'black': (30, 40), 'white': (37, 47), 'reset': (39, 49), 'lightblack_ex': (90, 100),
                 'lightwhite_ex': (97, 107)}
        for name, (fg, bg) in codes.items():
            f = AsciiFile()
            f['test', {'fgcolor': name, 'bgcolor': name}] = "TEST"
            self.assertTrue(str(f).startswith("\x1b[%dm\x1b[%dm" % (bg, fg)))
    
    def test_ascii_file_rendering(self):
        w = get_terminal_size().columns
        plain = lambda f: re.sub(r"\x1b\[[0-9;]*m", "", str(f))
        # escape codes do not count for adjusting ; sections with no style do not run together
        f = AsciiFile()
        f['q'] = "\x1b[3mab\x1b[0m"
        self.assertEqual(plain(f), "ab".center(w) + "\n ")
        f = AsciiFile()
        f += {'a': "x", 'b': "y"}
        self.assertEqual(str(f), "x\ny\n ")
        # background and foreground colors can be combined
        for fg in ["lolcat", "random", "red"]:
            f = AsciiFile()
            f['q', {'bgcolor': "green", 'fgcolor': fg}] = "ab"
            self.assertTrue(str(f).startswith("\x1b[42m"))
            self.assertEqual(plain(f), "ab".center(w) + "\n ")
        # the color applies after a reset code from the content too
        f['q', {'fgcolor': "red"}] = "\x1b[3ma\x1b[0mb"
        self.assertIn("\x1b[0m\x1b[31mb", str(f))
