# ASCIIstuff

ASCIIstuff is a small Python library and command-line tool for producing ASCII art: banners, cowsay-like characters, images converted to text, rainbow colors and quotes. It is typically used to give a command-line tool a nice welcome screen.

```pycon
>>> from asciistuff import Banner
>>> print(Banner("My Tool", font="slant"))
    __  ___         ______            __
   /  |/  /_  __   /_  __/___  ____  / /
  / /|_/ / / / /    / / / __ \/ __ \/ /
 / /  / / /_/ /    / / / /_/ / /_/ / /
/_/  /_/\__, /    /_/  \____/\____/_/
       /____/
```

## Features

| Feature | Description |
|---------|-------------|
| [`Banner`](objects.md#banner) | Text in large letters, with 200+ fonts and an automatic choice of a font that fits the terminal |
| [`Cowsay`](objects.md#cowsay) | Text in a speech or thought bubble, said by one of [60 characters](characters.md) |
| [`Image`](objects.md#image) | Image (JPG, PNG, ...) converted to text |
| [`Lolcat`](objects.md#lolcat) | Rainbow colors for a text or any other object |
| [`Quote`](objects.md#quote) | Formatted quote with its author, that a character can say |
| [`AsciiFile`](file.md) | File format (`.asc`) for combining and styling the objects above in *sections* |
| [Helper functions](functions.md) | Shortcuts for getting a banner or a quote in one call |
| [`asciistuff`](cli/asciistuff.md) | Command-line tool for displaying ASCII files and making characters speak |

## Where to go next

- [Installation](installation.md): how to install the package and what it requires
- [Getting started](getting-started.md): a tour of the library and recipes, such as adding a banner to your own tool
- [How it works](internals.md): how fonts are chosen, how images are converted, how colors are applied

## Credits

ASCIIstuff relies on [PyFiglet](https://github.com/pwaller/pyfiglet) for the fonts of the banners and on [Pillow](https://github.com/python-pillow/Pillow) for reading images. It adapts code from [pyasciigen](https://github.com/ajalt/pyasciigen) (images) and [lolcat](https://github.com/tehmaze/lolcat) (rainbow colors), and most of its characters come from [cowsay](https://github.com/cowsay-org/cowsay).
