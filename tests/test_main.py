#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""Main function tests.

"""
import io
import os
import sys
from asciistuff import *
from asciistuff.__main__ import main
from asciistuff.cowsay.cowacter import draw, EYES, UNSAFE_COWACTERS
from contextlib import redirect_stderr, redirect_stdout
from unittest import TestCase
from unittest.mock import patch


ASC = "test-main.asc"


class TestMain(TestCase):
    @classmethod
    def setUpClass(cls):
        f = AsciiFile()
        f['main'] = Banner("TEST")
        f.save(ASC)
    
    @classmethod
    def tearDownClass(cls):
        os.remove(ASC)
    
    def test_main(self):
        self.addCleanup(setattr, sys, "argv", sys.argv)
        self.addCleanup(os.remove, "test-bad.asc")
        with open("test-bad.asc", 'w') as f:
            f.write(".section: test[bad]")
        for name in ["does_not_exist", "test-bad.asc"]:
            sys.argv = ["asciistuff", name]
            self.assertRaises(SystemExit, main)
        sys.argv = ["asciistuff", ASC]
        self.assertIsNone(main())
        sys.argv = ["asciistuff", os.path.splitext(ASC)[0]]
        self.assertIsNone(main())
    
    def test_file_named_as_subcommand(self):
        self.addCleanup(os.remove, "cowsay.asc")
        with open("cowsay.asc", 'w') as f:
            f.write("CONTENT")
        out = io.StringIO()
        with patch("sys.argv", ["asciistuff", "cowsay.asc"]), redirect_stdout(out):
            main()
        self.assertIn("CONTENT", out.getvalue())
    
    def test_cowsay_subcommand(self):
        def run(*args, stdin=""):
            out = io.StringIO()
            with patch("sys.argv", ["asciistuff", "cowsay", *args]), patch("sys.stdin", io.StringIO(stdin)), redirect_stdout(out):
                main()
            return out.getvalue().rstrip("\n")
        # message from the arguments or, if there is none, from the standard input
        self.assertEqual(run("Hello", "world"), draw("default", "Hello world"))
        self.assertEqual(run("Hello", stdin="ignored"), draw("default", "Hello"))
        self.assertEqual(run(stdin="first\nsecond\n"), draw("default", "first\nsecond"))
        # options
        self.assertEqual(run("-c", "Robot", "-e", "happy", "-t", "-u", "Hi"),
                         draw("robot", "Hi", eyes="happy", thoughts=True, tongue=True))
        for _ in range(20):
            self.assertIn("Hi", run("-r", "Hi"))
        # lists
        self.assertEqual(len(run("-E", "-x").splitlines()), len(EYES))
        self.assertNotIn("stoned", run("-E"))
        for name in COWACTERS:
            self.assertEqual("< {} >".format(name) in run("-l"), name not in UNSAFE_COWACTERS)
        self.assertIn("< telebears >", run("-l", "-x"))
        self.assertIn("( owl, eyes: dead, thoughts )", run("-L"))
        # errors
        for args in [["-c", "does_not_exist", "Hi"], ["-e", "does_not_exist", "Hi"], ["-c", "owl", "-r", "Hi"], []]:
            with redirect_stderr(io.StringIO()):
                self.assertRaises(SystemExit, run, *args)
