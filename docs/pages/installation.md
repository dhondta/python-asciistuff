# Installation

ASCIIstuff requires Python 3.10 or later. It is available on [PyPI](https://pypi.org/project/asciistuff/):

```sh
pip install asciistuff
```

This installs the Python package, the [`asciistuff`](cli/asciistuff.md) command and two dependencies:

- [PyFiglet](https://github.com/pwaller/pyfiglet), for the fonts of the banners
- [Pillow](https://github.com/python-pillow/Pillow), for reading images

If you only need the command-line tool, [pipx](https://pipx.pypa.io) installs it in its own environment:

```sh
pipx install asciistuff
```

## Checking the installation

```console
$ asciistuff cowsay It works
 __________
< It works >
 ----------
     \   ^__^
      \  (oo)\_______
         (__)\       )\/\
             ||----w |
             ||     ||
```

## Installing the development version

```sh
pip install git+https://github.com/dhondta/python-asciistuff
```

See [Contributing](contributing.md) for working on the code.

## Upgrading from a version before 1.5.0

- `cowpy` and `colorama` are not dependencies anymore. If your own code imports them, add them to your dependencies.
- The `cowpy` command is not installed anymore. `asciistuff cowsay` [replaces it](cli/asciistuff.md#asciistuff-cowsay).
- `AsciiFile.save()` requires a path if none was set before, instead of writing to a file named `None.asc`.
- Files saved with `AsciiFile` hold the default `adjust=center`, so that they are still centered once loaded again.
- Importing `asciistuff` does not silence the Python warnings of your program anymore.
