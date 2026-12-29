# Getting started

This page goes through the main features, then gives a few [recipes](#recipes). The options of each object are detailed in [ASCII objects](objects.md).

## A first banner

```pycon
>>> from asciistuff import Banner
>>> print(Banner("Hello", font="standard"))
 _   _      _ _
| | | | ___| | | ___
| |_| |/ _ \ | |/ _ \
|  _  |  __/ | | (_) |
|_| |_|\___|_|_|\___/
```

Without `font`, one is chosen randomly each time among those that fit the terminal, so that a tool gets a different banner at each start:

```python
print(Banner("Hello"))
```

## Make someone say it

```pycon
>>> from asciistuff import Cowsay
>>> print(Cowsay("Hello, I am a snake!", cowacter="python"))
 ______________________
< Hello, I am a snake! >
 ----------------------
   \
    \    _____
     \  / o o \
    --<(       )
        \___   |
            |  |
     _______|  |_____
    (_________________)
     (_______________)___
      (_____________)____>
```

As for fonts, the character is random if `cowacter` is not set.

## Quote someone

```pycon
>>> from asciistuff import Quote
>>> print(Quote("Simple is better than complex.", "Tim Peters"))
"Simple is better than complex.",
                       Tim Peters
```

In a terminal, the quote is in italic and its author is dimmed. A character can also say the quote:

```pycon
>>> print(Quote("Simple is better than complex.", "Tim Peters", cowsay="owl"))
 ___________________________________
/ "Simple is better than complex.", \
\                        Tim Peters /
 -----------------------------------
     \
      \    ^_____^
       \  / o   o \
          \   v   /
          /(     )\
          \(:::::)/
        ====m===m====
```

## Add colors

`Lolcat` accepts a text or any other object:

```python
from asciistuff import Banner, Lolcat

print(Lolcat(Banner("Test")))
```

![Rainbow-colored banner](img/lolcat-example.png)

## Combine everything

An [`AsciiFile`](file.md) holds several objects in named *sections*, each with its own style:

```python
from asciistuff import AsciiFile, Banner, Quote

f = AsciiFile()
f['title', {'fgcolor': "lolcat"}] = Banner("My Tool", font="slant")
f['quote', {'adjust': "right", 'fgcolor': "cyan"}] = Quote("A nice quote", "me")
print(f)
f.save("tool.asc")
```

![Styled ASCII file](img/styled-file.png)

The saved file can be displayed with the [command-line tool](cli/asciistuff.md):

```sh
asciistuff tool.asc
```

## Recipes

### Welcome screen of a command-line tool

Save the ASCII file once, ship it next to your module (as package data) and display it when the tool starts:

```python
import os
import sys
from asciistuff import get_banner

def welcome():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tool.asc")
    if sys.stdout.isatty():  # not when the output is redirected to a file or another command
        print(get_banner("My Tool", path))
```

If `tool.asc` does not have a section named `title`, `My Tool` is displayed as a banner above its content.

### Different art at each start

`get_banner` also accepts a folder, in which it chooses a random ASCII file or image:

```python
print(get_banner("My Tool", "path/to/arts"))
```

### Quote of the day

With a file `quotes.csv` such as:

```csv
quote,author
Readability counts.,Tim Peters
```

`get_quote` chooses a random row:

```pycon
>>> from asciistuff import get_quote
>>> print(get_quote("quotes.csv", {'cowsay': "robot", 'adjust': "left"}))
 ________________________
/ "Readability counts.", \
\             Tim Peters /
 ------------------------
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
```

### Logo with a title

An image is converted to text, with the title above it:

```pycon
>>> from asciistuff import get_banner
>>> styles = {'title': {'adjust': "left"}, 'logo': {'adjust': "left", 'max_height': 8}}
>>> print(get_banner("Hi", "smiley.png", styles=styles))
 _ _  _
| | |<_>
|   || |
|_|_||_|


   /(((/
 ,*., ,.*,
 *,/. ./ *,
(/ (/ .( /(
(/ ,   , .(
,* ///// *,
 ,*.,.,.*.
   /(((/
```

### Small terminals

A `ValueError` is raised when an object cannot fit the terminal, or the given `width`. Catch it for falling back to a plain text:

```pycon
>>> def title(text, width=None):
...     try:
...         return str(Banner(text, width=width, font="standard"))
...     except ValueError:
...         return text
...
>>> print(title("My Tool", width=80))
 __  __         _____           _
|  \/  |_   _  |_   _|__   ___ | |
| |\/| | | | |   | |/ _ \ / _ \| |
| |  | | |_| |   | | (_) | (_) | |
|_|  |_|\__, |   |_|\___/ \___/|_|
        |___/
>>> print(title("My Tool", width=20))
My Tool
```

### Same output each time

Fonts and characters are chosen with Python's `random` module. Set `font` and `cowacter`, as in the examples of this documentation, for always getting the same output, e.g. in tests.
