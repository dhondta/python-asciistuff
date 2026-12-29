# -*- coding: UTF-8 -*-
import os
import sys
from argparse import ArgumentParser, RawDescriptionHelpFormatter

from . import __version__, from_file
from .cowsay.__main__ import main as cowsay


# each subcommand has its own parser and takes the list of arguments that follow its name
SUBCOMMANDS = {
    'cowsay': (cowsay, "display a message said by a character"),
}


def main():
    # not using argparse's subparsers, as the first argument can also be the path to an ASCII file
    if len(sys.argv) > 1 and sys.argv[1] in SUBCOMMANDS:
        return SUBCOMMANDS[sys.argv[1]][0](sys.argv[2:])
    epilog = "subcommands (see 'asciistuff SUBCOMMAND --help'):\n" + \
             "\n".join("  {:<20}  {}".format(name, descr) for name, (_, descr) in SUBCOMMANDS.items())
    parser = ArgumentParser(prog="asciistuff", usage="%(prog)s [-h] [--version] ascii_file\n"
                            "       %(prog)s {{{}}} ...".format(",".join(SUBCOMMANDS)),
                            description="Display an ASCII file (.asc) or run a subcommand.", epilog=epilog,
                            formatter_class=RawDescriptionHelpFormatter)
    parser.add_argument("ascii_file", help="path to the ASCII file (the .asc extension can be omitted)")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args()
    f = args.ascii_file
    if not f.endswith(".asc"):
        f += ".asc"
    if not os.path.isfile(f):
        parser.error("'{}' does not exist".format(f))
    try:
        print(from_file(f))
    except ValueError as e:
        parser.error("'{}' is not a valid ASCII file ({})".format(f, e))


if __name__ == "__main__":
    main()
