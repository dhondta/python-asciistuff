# -*- coding: UTF-8 -*-
from .__common__ import *
from .cowsay import Cowsay

__all__ = ["Quote"]


class Quote(Object):
    """ Quote formatted in a nice-looking fashion.
    
    This can convert the quote to a Cowsay if specified.
     
    :param quote:  quote to be displayed
    :param source: quote's source
    :param width:  desired text width in characters
    :param margin: margin [0, .5[
    :param cowsay: cowsay settings ; character (cowacter) or (cowacter, dict of parameters)
    """
    def __init__(self, quote, source=None, width=None, margin=.1, cowsay=None):
        if not 0 <= margin < .5:
            raise ValueError("Bad margin value (should belong to [0,.5[)")
        self.quote = quote
        self.source = source or "unknown"
        self.width = int((width or get_terminal_size().columns) * (1 - 2 * margin))
        self.cowsay = cowsay
        str(self)
    
    def __str__(self):
        c = self.cowsay
        if c:
            if isinstance(c, str):
                c = (c, {})
            elif not (isinstance(c, (list, tuple)) and len(c) == 2 and isinstance(c[1], dict)):
                raise ValueError("Bad cowsay parameters")
            # use the same text width as Cowsay so that it does not wrap the lines again
            t = str(Cowsay(strip_escape_codes(self.__format(self.width-6)), self.width, c[0], **c[1]))
        else:
            t = self.text
        Object.check_width(t, self.width)
        return t
    
    def __format(self, width):
        # wrap and align the raw text first, then add the escape codes, as these would count in the width
        lines = wrap("\"{}\",".format(self.quote.strip()), width)
        w, q = max(map(len, lines)), "\n".join(lines)
        end = q.rindex("\"")
        q = "\"\x1b[3m" + q[1:end] + "\x1b[0m" + q[end:]
        return "\n".join([q] + [" " * (w - len(l)) + f"\x1b[2m{l}\x1b[0m" for l in wrap(self.source, width)])
    
    @property
    def text(self):
        return self.__format(self.width-5)
