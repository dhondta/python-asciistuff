# -*- coding: UTF-8 -*-
import os
import sys
from argparse import ArgumentParser

from .cowacter import *
from ..__common__ import *


def _print_characters(names, eyes, variations=False):
    """ Print the characters with their name in the bubble, optionally with every variation of the options. """
    for name in names:
        if not variations:
            print(draw(name, name))
            continue
        for e in eyes:
            for extra in ["", "thoughts", "tongue"]:
                text = "{}, eyes: {}{}".format(name, e, ", " + extra if extra else "")
                print(draw(name, text, eyes=e, **({extra: True} if extra else {})))


def main(args=None):
    """ Run the "cowsay" subcommand of the asciistuff tool.
    
    :param args: list of arguments (default: those from the command line)
    """
    parser = ArgumentParser(prog="asciistuff cowsay",
                            description="Display a message said by a character, in the fashion of cowsay.")
    parser.add_argument("message", nargs="*", help="message to be displayed (default: read from the standard input)")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("-c", "--cowacter", type=str.lower, default="default",
                       help="character to be used (case insensitive)")
    group.add_argument("-r", "--random", action="store_true",
                       help="choose a random character, with random options for those not set")
    parser.add_argument("-e", "--eyes", help="name of a pair of eyes (see --list-eyes) or the 2 characters to be used")
    parser.add_argument("-t", "--thoughts", action="store_true", help="make the character think instead of speak")
    parser.add_argument("-u", "--tongue", action="store_true", help="make the character stick its tongue out")
    parser.add_argument("-x", "--nsfw", action="store_true",
                        help="include 'not safe for work' characters and eyes in the lists and in the random choice")
    parser.add_argument("-l", "--list", action="store_true", help="list the available characters")
    parser.add_argument("-L", "--list-variations", action="store_true",
                        help="list the available characters with all their variations")
    parser.add_argument("-E", "--list-eyes", action="store_true", help="list the available eyes")
    args = parser.parse_args(args)
    names = [n for n in COWACTERS if args.nsfw or n not in UNSAFE_COWACTERS]
    eyes = [e for e in EYES if args.nsfw or e not in UNSAFE_EYES]
    try:
        if args.list or args.list_variations:
            _print_characters(names, eyes, args.list_variations)
        if args.list_eyes:
            for name in eyes:
                print("{}: {}".format(name, EYES[name]))
        if args.list or args.list_variations or args.list_eyes:
            return
        # only read the standard input when there is no message, for not waiting on it needlessly
        message = " ".join(args.message)
        if message == "" and not sys.stdin.isatty():
            message = sys.stdin.read()
        if message.strip() == "":
            parser.error("no message to display")
        name = args.cowacter
        options = {'eyes': args.eyes or "default", 'thoughts': args.thoughts, 'tongue': args.tongue}
        if args.random:
            name = choice(names)
            options = {'eyes': args.eyes or choice(eyes), 'thoughts': args.thoughts or choice([False, True]),
                       'tongue': args.tongue or choice([False, True])}
        # the borders of the bubble take 4 characters
        width = max(1, get_terminal_size().columns - 4)
        text = "\n".join(Object.wrap(line, width) for line in message.strip("\r\n").splitlines())
        try:
            print(draw(name, text, **options))
        except ValueError as e:
            parser.error(str(e))
    except BrokenPipeError:  # pragma: no cover
        # e.g. when piping to "head" ; avoid another error when Python flushes the standard output at exit
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())


if __name__ == "__main__":
    main()
