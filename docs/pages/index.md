# ASCIIstuff

ASCIIstuff is a tiny library that gathers some fun ASCII-art-related features. It leverages:

- [`PyFiglet`](https://github.com/pwaller/pyfiglet) for converting text to a nice banner.
- [`Pillow`](https://github.com/python-pillow/Pillow) for converting images (JPG, PNG, ...) to ASCII art, with an algorithm inspired by [`pyasciigen`](https://github.com/ajalt/pyasciigen).

It has its own implementation of [`cowsay`](https://github.com/cowsay-org/cowsay), with most of the original characters and additional ones.

It also features an [ASCII file format](file.md) (`.asc`) with a small set of options for styling combinations of these [ASCII art objects](objects.md).

## Setup

This library requires Python 3.10 or later. It is available on [PyPI](https://pypi.org/project/asciistuff/):

```sh
pip install asciistuff
```

## Quick start

```python
from asciistuff import AsciiFile, Banner, Quote

f = AsciiFile()
f['title', {'fgcolor': "lolcat"}] = Banner("My Tool")
f['quote', {'adjust': "right"}] = Quote("A nice quote", "me")
print(f)            # render the sections with their styles
f.save("tool.asc")  # save them for later use
```

The saved file can then be displayed from the terminal:

```sh
asciistuff tool.asc
```
