# -*- coding: UTF-8 -*-
"""Conversion of images to ASCII arts.

This module is adapted from https://github.com/ajalt/pyasciigen, distributed with the following notice:

Copyright (c) 2012 AJ Alt

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
documentation files (the "Software"), to deal in the Software without restriction, including without limitation the
rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the
Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

"""
from math import ceil
from PIL import Image as PILImg, ImageDraw, ImageEnhance, ImageFont

from .__common__ import *

__all__ = ["Image"]


FONT_TYPES = tuple([getattr(ImageFont, attr) for attr in dir(ImageFont) if attr.endswith("Font")])


get_size    = lambda font, text: tuple(max(1, ceil(x)) for x in font.getbbox(text)[-2:])
is_PIL_font = lambda f: isinstance(f, FONT_TYPES)


class Image(Object):
    """ Image as an ASCII art.
    
    This converts an image (JPG, PNG, ... ; anything that can be opened with PIL) to an ASCII art using an input
     character set and the character density to match input image's brightness and contrast.
     
    This class is adapted from: https://raw.githubusercontent.com/ajalt/pyasciigen/master/asciigen.py
    
    :param path:       path to the image
    :param width:      desired width in characters
    :param brightness: image's brightness
    :param contrast:   image's contrast
    :param font:       PIL font object or path to a custom font (TrueType, OpenType or PIL bitmap font)
    :param charset:    character set for the ASCII art
    
    NB: system's fonts can be found back with e.g. the following commands:
        >>> matplotlib.font_manager
        >>> matplotlib.font_manager.findSystemFonts(fontpaths=None, fontext='ttf')
    """
    def __init__(self, path, width=None, brightness=None, contrast=None, font=None, charset=".,*@%#/( ", strip=False):
        # set the font and image first to reset every other parameter
        self.font = font
        self.image = str(path)
        # now set the parameters
        self.width = width or get_terminal_size().columns
        self.contrast = contrast
        self.brightness = brightness
        self.charset = charset
        self.strip = strip
    
    def __str__(self):
        w, h = self.__size
        # then resize the original image
        pixels = self.__img.resize((w, h), PILImg.Resampling.LANCZOS).convert("L").load()
        # now build the output string
        s, l = "", len(self.__charset)
        for y in range(h):
            for x in range(w):
                i = int(round(pixels[x, y] / 255. * (l - 1) + 0.5))
                s += self.__charset[min(i, l - 1)]
            s += "\n"
        # now remove every heading and trailing blank line
        if self.strip:
            lines = s.split("\n")
            while len(lines) > 0 and lines[0].strip() == "":
                lines.pop(0)
            while len(lines) > 0 and lines[-1].strip() == "":
                lines.pop()            
            return "\n".join(lines)
        return s
    
    @property
    def brightness(self):
        return self.__brightness
    
    @brightness.setter
    def brightness(self, brightness):
        # successive brightness changes are multiplicative
        self.__brightness *= brightness or 1
        if brightness is not None:
            self.__img = ImageEnhance.Brightness(self.__img).enhance(brightness)
    
    @property
    def charset(self):
        return self.__charset
    
    @charset.setter
    def charset(self, value):
        def __char_density(c):
            # get the number of pixels from a rendered character
            i = PILImg.new("1", get_size(self.__font, c), color=255)
            ImageDraw.Draw(i).text((0, 0), c, fill=0, font=self.__font)
            return i.histogram()[0]
        # sort the charset, taking character densities into account
        self.__charset = "".join(list(sorted(dict.fromkeys(value), key=__char_density, reverse=True)))
    
    @property
    def charsize(self):
        return self.__charsize
    
    @property
    def contrast(self):
        return self.__contrast
    
    @contrast.setter
    def contrast(self, contrast):
        # successive contrast changes are multiplicative
        self.__contrast *= contrast or 1
        if contrast is not None:
            self.__img = ImageEnhance.Contrast(self.__img).enhance(contrast)
    
    @property
    def font(self):
        return self.__font
    
    @font.setter
    def font(self, font):
        if font is None:
            font = ImageFont.load_default()
        elif isinstance(font, str):
            try:
                font = ImageFont.truetype(font)
            except OSError:
                font = ImageFont.load(font)
        if not is_PIL_font(font):
            raise ValueError("Bad font")
        self.__font = font
        # get the size of a sample character
        self.__charsize = get_size(self.__font, "X")
    
    @property
    def image(self):
        return self.__img
    
    @image.setter
    def image(self, path):
        # reset the image object and its related parameters
        with PILImg.open(str(path)) as i:
            # some modes (e.g. palette-based images) do not support brightness and contrast enhancement
            self.__img = i.convert(i.mode if i.mode in ["L", "LA", "RGB", "RGBA"] else "RGB")
        self.__brightness = 1
        self.__contrast = 1
        # as characters are not squares, take the character ratio into account
        w, h = self.__img.size[0] / self.__charsize[0], self.__img.size[1] / self.__charsize[1]
        self.__aspectratio = w / h
        # keep the current width, if any, when replacing the image
        self.__size = [getattr(self, "_Image__size", [w])[0], h]
        self.width = None
    
    @property
    def height(self):
        return self.__size[1]
    
    @height.setter
    def height(self, value):
        self.__size[1] = max(1, round(value or self.__size[1]))
        # adapt the width with the original aspect ratio
        self.__size[0] = max(1, round(self.__size[1] * self.__aspectratio))
    
    @property
    def size(self):
        return self.__size
    
    @size.setter
    def size(self, size):
        self.__size = list(size)
    
    @property
    def width(self):
        return self.__size[0]
    
    @width.setter
    def width(self, value):
        self.__size[0] = max(1, round(value or self.__size[0]))
        # adapt the height with the original aspect ratio
        self.__size[1] = max(1, round(self.__size[0] / self.__aspectratio))

