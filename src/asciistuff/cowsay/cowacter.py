# -*- coding: UTF-8 -*-
"""Drawing of characters with a speech or thought bubble, in the fashion of cowsay.

Each text file from the "characters" folder is a character, whose name is the file name without the extension. A drawing
 can contain the following placeholders:
- {thoughts}: line from the bubble to the character (1 character)
- {eyes}:     both eyes (2 characters) ; {left} and {right} can be used instead for separate eyes (1 character each)
- {tongue}:   tongue (2 characters)

The following characters were drawn for this package: bat, bee, cactus, crab, duck, ghost, octopus, owl, python, robot,
 rocket, snail, squirrel, ufo, whale, wizard.
The other ones come from cowsay (https://github.com/cowsay-org/cowsay), licensed under the GPLv3 or later:
 Copyright 1999-2002 Tony Monroe
 Copyright 2016-2024 Andrew Janke
 Copyright 2022-2024 Cowsay contributors on GitHub
satanic, sodomized and telebears are only in its original version (https://github.com/tnalpgge/rank-amateur-cowsay),
 licensed under the GPLv3.
They were modified in December 2026: converted to the format above, with some of them renamed or shifted.

Credits and notices from the original files:
- bongcow, supermilker (probably): Lars Smith (lars@csua.berkeley.edu)
- dragonandcow (possibly): kube@csua.berkeley.edu
- flamingsheep, vader: Geordan Rosario (geordan@csua.berkeley.edu)
- mutilated: aspolito@csua.berkeley.edu
- skeleton: {appel,kube,rowe}@csua.berkeley.edu
- threeeyes: dpetrou@csua.berkeley.edu
- tux: (c) pborys@p-soft.silesia.linux.org.pl
- www: lim@csua.berkeley.edu
- satanic, small, sodomized, surgery, telebears, udder: unknown artist

"""
from functools import lru_cache
from pathlib import Path


__all__ = ["draw", "list_cowacters", "resolve_options", "COWACTERS", "EYES", "UNSAFE_COWACTERS", "UNSAFE_EYES"]


CHARACTERS_PATH = Path(__file__).parent / "characters"
# these ones are never chosen randomly, unless they are explicitly part of the set of characters to choose from
UNSAFE_COWACTERS = ("bongcow", "headincow", "sodomized", "telebears")
UNSAFE_EYES = ("stoned", )

EYES = {
    'default':  "oo",
    'borg':     "==",
    'crying':   "TT",
    'dead':     "xx",
    'greedy':   "$$",
    'happy':    "^^",
    'paranoid': "@@",
    'sleepy':   "~~",
    'stoned':   "**",
    'tired':    "--",
    'wink':     "o-",
    'wired':    "OO",
    'young':    "..",
}


def list_cowacters():
    """ List the names of the available characters, that is, the text files from the "characters" folder. """
    return sorted(path.stem for path in CHARACTERS_PATH.glob("*.txt"))


COWACTERS = list_cowacters()


@lru_cache(maxsize=None)
def _load(name):
    if name not in COWACTERS:
        raise ValueError("Cowacter '{}' does not exist".format(name))
    return (CHARACTERS_PATH / (name + ".txt")).read_text(encoding="utf-8").rstrip("\n")


def _bubble(lines, thoughts=False):
    """ Frame the lines, either with a speech or with a thought bubble. """
    width = max(map(len, lines))
    if thoughts:
        borders = ["()"] * len(lines)
    elif len(lines) == 1:
        borders = ["<>"]
    else:
        borders = ["/\\"] + ["||"] * (len(lines) - 2) + ["\\/"]
    yield " " + "_" * (width + 2) + " "
    for line, (left, right) in zip(lines, borders):
        yield f"{left} {line.ljust(width)} {right}"
    yield " " + "-" * (width + 2) + " "


def resolve_options(eyes="default", thoughts=False, tongue=False):
    """ Compute the values of the placeholders that can be used in the drawing of a character.
    
    :param eyes:     name of a pair of eyes (see EYES) or the 2 characters to be used
    :param thoughts: whether the character thinks instead of speaking
    :param tongue:   whether the character sticks its tongue out
    """
    pair = EYES.get(eyes, eyes)
    if not isinstance(pair, str) or len(pair) != 2:
        raise ValueError("Bad eyes ; should be 2 characters or one of: {}".format(", ".join(EYES)))
    return {'eyes': pair, 'left': pair[0], 'right': pair[1], 'thoughts': "\\o"[bool(thoughts)],
            'tongue': ["  ", "U "][bool(tongue)]}


def draw(name, text, **options):
    """ Draw a character with the given text in its bubble.
    
    :param name:    name of the character
    :param text:    text to be displayed, already wrapped
    :param options: see resolve_options
    """
    drawing, values = _load(name), resolve_options(**options)
    # do not use str.format, as drawings can contain curly brackets
    for placeholder, value in values.items():
        drawing = drawing.replace("{%s}" % placeholder, value)
    lines = [line.rstrip() for line in drawing.split("\n")]
    return "\n".join([*_bubble(text.split("\n"), options.get('thoughts', False)), *lines])
