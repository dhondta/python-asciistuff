import csv
import os
import random
import string

from .__info__ import __author__, __copyright__, __license__, __version__
from .__common__ import FONTS
from .banner import *
from .banner import __all__ as _banner
from .cowsay import *
from .cowsay import __all__ as _cowsay
from .file import *
from .file import __all__ as _file
from .image import *
from .image import __all__ as _image
from .lolcat import *
from .lolcat import __all__ as _lolcat
from .quote import *
from .quote import __all__ as _quote


__all__ = _banner + _cowsay + _file + _image + _lolcat + _quote + ["from_file", "get_banner", "get_quote"]


def from_file(path=None):
    """ Get an ASCII art from an ASCII file. """
    return get_banner(path=path, img_ext=())


def get_banner(text=None, path=None, img_ext=(".jpg", ".jpeg", ".png"), styles={}):
    """ Display an ASCII art from a given text and/or a path.
    
    :param text:    text to be displayed
    :param path:    where a ASCII art could be found (folder or file)
    :param img_ext: image extensions to be considered (must be readable by PIL)
    :param styles:  section styles, taking default sections "title" and "logo" into consideration ; "logo" also accepts
                     "max_height", the maximum height of the image in lines (default: 20)
    """
    if path is None:
        if text is None:
            return
        asc = AsciiFile()
        asc["title", styles.get("title", {})] = Banner(text)
    else:
        # if path is a folder, randomly choose a valid file
        if os.path.isdir(path):
            _ = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f)) and \
                 any(f.lower().endswith(e) for e in [".asc"] + list(img_ext))]
            if len(_) > 0:
                path = os.path.join(path, random.choice(_))
        # now handle valid file extensions
        if path.endswith(".asc"):
            asc = AsciiFile(path)
            if asc.get("title") is None and text is not None:
                _ = AsciiFile()
                _["title", styles.get("title", {})] = Banner(text)
                for k, v, p in asc.items():
                    _[k, p] = v
                asc = _
        elif any(path.lower().endswith(e) for e in img_ext):
            asc = AsciiFile()
            if text is not None:
                asc["title", styles.get("title", {})] = Banner(text)
            s = dict(styles.get("logo", {}))
            max_height = s.pop('max_height', 20)  # not a section parameter
            i = Image(path)
            i.height = min(i.height, max_height)
            asc["logo", s] = i
        # or retry only using the provided text
        else:
            return get_banner(text, styles=styles)
    return str(asc)


def get_quote(path="quotes.csv", style={}):
    """ Get a random quote from the given CSV file, which shall have the columns "quote" and "author". The quote and its
         author shall only consist of printable ASCII characters.
    
    :param path:  path to the CSV file
    :param style: main section style ; it also accepts "cowsay", the cowsay settings of the Quote object
    """
    if not os.path.isfile(path) or not path.endswith(".csv"):
        raise ValueError("Not a valid file")
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if not {'author', 'quote'} <= set(reader.fieldnames or []):
            raise ValueError("Bad quotes file format")
        quotes = [(row['quote'], row['author'] or "") for row in reader if row['quote']]
    if len(quotes) == 0:
        raise ValueError("Empty quotes file")
    quote = random.choice(quotes)
    if not all(c in string.printable for x in quote for c in x):
        raise ValueError("Invalid quote (bad characters)")
    style = dict(style)
    cowsay = style.pop('cowsay', None)  # not a section parameter
    asc = AsciiFile()
    asc['main', style] = Quote(*quote, cowsay=cowsay)
    return str(asc)
