<p align="center" id="top"><img src="https://github.com/dhondta/python-asciistuff/raw/main/docs/pages/img/logo.png"></p>
<h1 align="center">ASCIIstuff <a href="https://twitter.com/intent/tweet?text=ASCIIstuff%20-%20Fancy%20styled%20banner%20for%20your%20CLI%20tool.%0D%0APython%20library%20for%20making%20ASCII%20banners%20relying%20on%20PyFiglet%20and%20Pillow.%0D%0Ahttps%3a%2f%2fgithub%2ecom%2fdhondta%2fpython-asciistuff%0D%0A&hashtags=python,programming,asciiart,banners"><img src="https://img.shields.io/badge/Tweet--lightgrey?logo=twitter&style=social" alt="Tweet" height="20"/></a></h1>
<h3 align="center">Make a styled banner for your CLI tool.</h3>

[![PyPi](https://img.shields.io/pypi/v/asciistuff.svg)](https://pypi.org/project/asciistuff/)
[![Python Versions](https://img.shields.io/pypi/pyversions/asciistuff.svg)](https://pypi.org/project/asciistuff/)
[![Read The Docs](https://readthedocs.org/projects/python-asciistuff/badge/?version=latest)](https://python-asciistuff.readthedocs.io/en/latest/?badge=latest)
[![Build Status](https://github.com/dhondta/python-asciistuff/actions/workflows/python-package.yml/badge.svg)](https://github.com/dhondta/python-asciistuff/actions/workflows/python-package.yml)
[![Security](https://github.com/dhondta/python-asciistuff/actions/workflows/security.yml/badge.svg)](https://github.com/dhondta/python-asciistuff/actions/workflows/security.yml)
[![Coverage Status](https://raw.githubusercontent.com/dhondta/python-asciistuff/coverage-badge/docs/coverage.svg)](#)
[![License](https://img.shields.io/pypi/l/asciistuff.svg)](https://pypi.org/project/asciistuff/)

This library makes ASCII art from texts and images: banners, cowsay-like characters, converted images, rainbow colors and quotes. It helps give a command-line tool a nice welcome screen, with a few lines of Python or straight from the terminal.

```sh
pip install asciistuff
```

It requires Python 3.10 or later and relies on [PyFiglet](https://github.com/pwaller/pyfiglet/) and [Pillow](https://github.com/python-pillow/Pillow/). It has its own implementation of [cowsay](https://github.com/cowsay-org/cowsay), with additional characters.

## :fast_forward: Quick Start

Combine a banner and a quote, style them and save them to a file:

```python
from asciistuff import AsciiFile, Banner, Quote

f = AsciiFile()
f['title', {'fgcolor': "lolcat"}] = Banner("My Tool", font="slant")
f['quote', {'adjust': "right", 'fgcolor': "cyan"}] = Quote("A nice quote", "me")
print(f)
f.save("tool.asc")
```

![Styled ASCII file](https://raw.githubusercontent.com/dhondta/python-asciistuff/main/docs/pages/img/styled-file.png)

Display it again from your own tool:

```python
from asciistuff import get_banner

print(get_banner(path="tool.asc"))
```

Or from the terminal:

```sh
asciistuff tool.asc
```

## :sunglasses: Usage

### Banner

There are more than 200 fonts. Without `font`, one that fits the terminal is chosen randomly.

```pycon
>>> from asciistuff import Banner
>>> print(Banner("Test", font="banner3-D"))
'########:'########::'######::'########:
... ##..:: ##.....::'##... ##:... ##..::
::: ##:::: ##::::::: ##:::..::::: ##::::
::: ##:::: ######:::. ######::::: ##::::
::: ##:::: ##...:::::..... ##:::: ##::::
::: ##:::: ##:::::::'##::: ##:::: ##::::
::: ##:::: ########:. ######::::: ##::::
:::..:::::........:::......::::::..:::::
```

### Cowsay

Choose among 60 characters, change their eyes, make them think or stick their tongue out.

```pycon
>>> from asciistuff import Cowsay
>>> print(Cowsay("Hello, human!", cowacter="robot"))
 _______________
< Hello, human! >
 ---------------
     \       |
      \   ___|___
       \ |  ___  |
         | |o o| |
         |  ===  |
         |       |
         |_______|
        /|  :::  |\
       d |  :::  | b
         |_______|
          |_| |_|
>>> print(Cowsay("Zzz...", cowacter="ghost", eyes="sleepy", thoughts=True))
 ________
( Zzz... )
 --------
     o
      o     .-----.
       o   /       \
          |  ~   ~  |
          |    O    |
          |         |
          |  .   .  |
          '\/ \_/ \/'
```

This is also available from the terminal:

```sh
asciistuff cowsay -c robot "Hello, human!"
fortune | asciistuff cowsay -r              # random character
asciistuff cowsay -l                        # list the characters
```

### Image

Convert any image that Pillow can read, with control over its size, contrast, brightness and characters.

```pycon
>>> from asciistuff import Image
>>> print(Image("smiley.png", width=44, strip=True))
                  ,.////..,
             ,.(#%@@@@@@@@%#*/,
           .*%@@@@%#****#%@@@@%#.
         .#@@@%*/,        ,.(#@@@#/
        (@@@#/                .*@@@*,
      ,#@@#.                    .*@@%.
     ,%@@*                        /@@%.
    ,%@@(                          /%%%.
    #@@*      /*(          /*(,     /@%%
   /@%#      *@@@*        (@@@%      *@@*
   %%@.     ,@%%%@.       %%%%@/     ,%%%,
  .@@#      ,@%%%@,       %@%%@.      *@@(
  (%@(       (@@@(        .%@@*       .@@#
  #@@.        ,/,          ,/.        ,%@%
  #@@.                                 %@%
  #@@.                                ,%@%
  (%@/                                .@@#
  /@@#      (#/              ,#(,     (@%(
   %%@.     #@%.            ,%@%,     %%@,
   (@%#      *@@*.        ,(%@#,     (@@*
    %@@(      /%@@%*(//(*#@@%(      .%%%,
    ,%%@/       /*%@@@@@@%#/,      .%%@/
     .%@@(         ,.//.,         .%@@/
      .%@@*,                    ,(@@%/
       ,*@@%*,                ,(%@@#,
         /#@@@#(.          ,/*%@@%(
           /#@@@@%#*((((*#%@@@@%(
             .(#%@@@@@@@@@@%#(.
                 ,./((((//.
```

### Lolcat

Add rainbow colors to a text or to any other object.

```python
from asciistuff import Banner, Lolcat

print(Lolcat(Banner("Test"), spread=1))
```

![Lolcat example](https://raw.githubusercontent.com/dhondta/python-asciistuff/main/docs/pages/img/lolcat-example.png)

### Quote

Format a quote with its author, and let a character say it.

```pycon
>>> from asciistuff import Quote
>>> print(Quote("This is a nice quote", "me"))
"This is a nice quote",
                     me
>>> print(Quote("This is another nice quote", "John Doe", cowsay="owl"))
 _______________________________
/ "This is another nice quote", \
\                      John Doe /
 -------------------------------
     \
      \    ^_____^
       \  / o   o \
          \   v   /
          /(     )\
          \(:::::)/
        ====m===m====
```

## :book: Documentation

The [documentation](https://python-asciistuff.readthedocs.io/en/latest/) goes further:

- [Getting started](https://python-asciistuff.readthedocs.io/en/latest/getting-started.html), with recipes such as the welcome screen of a tool or a quote of the day
- [Command-line tool](https://python-asciistuff.readthedocs.io/en/latest/cli/asciistuff.html)
- [ASCII objects](https://python-asciistuff.readthedocs.io/en/latest/objects.html) and all their options
- [ASCII file format](https://python-asciistuff.readthedocs.io/en/latest/file.html), for combining and styling objects
- [How it works](https://python-asciistuff.readthedocs.io/en/latest/internals.html)

Contributions are welcome, for instance new characters: see [Contributing](https://python-asciistuff.readthedocs.io/en/latest/contributing.html).


<p align="center"><a href="#top"><img src="https://img.shields.io/badge/Back%20to%20top--lightgrey?style=social" alt="Back to top" height="20"/></a></p>
