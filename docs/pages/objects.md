# ASCII objects

ASCIIstuff provides five objects. Each one is created from a text or an image, and is rendered when converted to a string:

- [`Banner`](#banner): a text in large letters
- [`Cowsay`](#cowsay): a text in a bubble, said by a character
- [`Image`](#image): an image converted to text
- [`Lolcat`](#lolcat): a rainbow-colored text
- [`Quote`](#quote): a quote with its author

They share a few principles:

- `print(obj)` displays the object, including its colors and text styles. In an interactive session, typing `obj` alone displays it without them.
- The attributes can be changed afterwards. The next rendering takes the changes into account.
- `width`, for those that have it, is expressed in characters and defaults to the width of the terminal.
- A `ValueError` is raised if the object cannot fit the width.

The examples on this page use a width of 80 characters.

## `Banner`

A banner is a text in large letters, for instance the name of a tool.

| Option | Default | Description |
|--------|---------|-------------|
| `text` | *required* | text to be displayed |
| `width` | terminal width | maximum width in characters |
| `font` | `None` | name of the font ; `None` means a random one |
| `multiline` | `False` | whether the text can be split on multiple lines |
| `autofont` | `False` | whether another font is chosen if the given one does not suit ; if not, a `ValueError` is raised |
| `fontset` | `FONTS` | list of the fonts to choose from |

### Choosing a font

```pycon
>>> from asciistuff import Banner, FONTS
>>> for font in ["small", "doom", "banner3-D", "bubble"]:
...     print(Banner("Test", font=font))
...
 _____       _
|_   _|__ __| |_
  | |/ -_|_-<  _|
  |_|\___/__/\__|


 _____         _
|_   _|       | |
  | | ___  ___| |_
  | |/ _ \/ __| __|
  | |  __/\__ \ |_
  \_/\___||___/\__|



'########:'########::'######::'########:
... ##..:: ##.....::'##... ##:... ##..::
::: ##:::: ##::::::: ##:::..::::: ##::::
::: ##:::: ######:::. ######::::: ##::::
::: ##:::: ##...:::::..... ##:::: ##::::
::: ##:::: ##:::::::'##::: ##:::: ##::::
::: ##:::: ########:. ######::::: ##::::
:::..:::::........:::......::::::..:::::

  _   _   _   _
 / \ / \ / \ / \
( T | e | s | t )
 \_/ \_/ \_/ \_/
```

`FONTS` lists the available names. They are a selection of the fonts from PyFiglet:

```pycon
>>> len(FONTS)
209
>>> "slant" in FONTS
True
>>> Banner.font_exists("does_not_exist")
False
```

The [FIGlet font database](https://www.figlet.org/cgi-bin/fontdb.cgi) shows examples of FIGlet fonts. Another font from PyFiglet can be used by adding it to `fontset`, e.g. `Banner("Test", font="digital", fontset=["digital"])`.

### Random fonts

When `font` is not set, a font that fits the width is chosen randomly. `refactor` makes a new random choice, and `fontset` restricts it to the given fonts:

```python
b = Banner("Test", fontset=["slant", "small", "standard"])
print(b.font)   # e.g. small
b.refactor()
print(b.font)   # e.g. slant
```

### Changing the font or the text

```pycon
>>> b = Banner("Test", font="small")
>>> b.font = "standard"
>>> b.text = "New"
>>> print(b)
 _   _
| \ | | _____      __
|  \| |/ _ \ \ /\ / /
| |\  |  __/\ V  V /
|_| \_|\___| \_/\_/
>>> b.font = "does_not_exist"
Traceback (most recent call last):
  [...]
ValueError: Font not handled
```

### Long texts

By default, a text that does not fit on a single line is refused. Set `multiline` for splitting it between words:

```pycon
>>> Banner("A longer title", width=50, font="small")
Traceback (most recent call last):
  [...]
ValueError: Font too big or text too large for a single line
>>> print(Banner("A longer title", width=50, font="small", multiline=True))
   _     _
  /_\   | |___ _ _  __ _ ___ _ _
 / _ \  | / _ \ ' \/ _` / -_) '_|
/_/ \_\ |_\___/_||_\__, \___|_|
                   |___/
 _   _ _   _
| |_(_) |_| |___
|  _| |  _| / -_)
 \__|_|\__|_\___|
```

If the text matters more than the font, `autofont` replaces the font when it does not suit:

```python
Banner("A longer title", font="banner3-D", autofont=True)
```

## `Cowsay`

A text in a speech or thought bubble, said by a character, in the fashion of the [cowsay](https://en.wikipedia.org/wiki/Cowsay) program.

| Option | Default | Description |
|--------|---------|-------------|
| `text` | *required* | text to be displayed ; its line breaks are kept |
| `width` | terminal width | maximum width in characters |
| `cowacter` | `None` | name of the [character](characters.md) ; `None` or `"random"` means a random one |
| `autocowacter` | `False` | whether another character is chosen if the given one does not suit ; if not, a `ValueError` is raised |
| `cowacterset` | `COWACTERS` | list of the characters to choose from |
| `eyes` | `"default"` | two characters or a [name](characters.md#eyes) |
| `thoughts` | `False` | whether the character thinks instead of speaking |
| `tongue` | `False` | whether the character sticks its tongue out |

```pycon
>>> from asciistuff import Cowsay
>>> c = Cowsay("Hello!", cowacter="default")
>>> print(c)
 ________
< Hello! >
 --------
     \   ^__^
      \  (oo)\_______
         (__)\       )\/\
             ||----w |
             ||     ||
```

### Changing the character

```pycon
>>> c.cowacter = "duck"
>>> print(c)
 ________
< Hello! >
 --------
    \
     \     __
      \  _( o)
        <__  \______
           \        )>
            \______/
          ~~~~~~~~~~~~~
```

`refactor` makes a new random choice:

```python
c.refactor()
```

### Eyes, thoughts and tongue

These options are set when creating the object, or later through its attribute `options`:

```pycon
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
>>> c = Cowsay("Hello!", cowacter="default")
>>> c.options['eyes'] = "^-"
>>> c.options['tongue'] = True
>>> print(c)
 ________
< Hello! >
 --------
     \   ^__^
      \  (^-)\_______
         (__)\       )\/\
          U  ||----w |
             ||     ||
```

### Long texts

The text is wrapped to the width:

```pycon
>>> text = "Beautiful is better than ugly. Explicit is better than implicit."
>>> print(Cowsay(text, width=40, cowacter="small"))
 ___________________________________
/ Beautiful is better than ugly.    \
\ Explicit is better than implicit. /
 -----------------------------------
       \   ,__,
        \  (oo)____
           (__)    )\
              ||--|| *
```

## `Image`

An image converted to text: the darker a pixel, the denser the character.

| Option | Default | Description |
|--------|---------|-------------|
| `path` | *required* | path to the image, in any format that Pillow can read |
| `width` | terminal width | width in characters ; the height follows from the aspect ratio of the image |
| `brightness` | `None` | brightness factor ; below 1 is darker, above 1 is brighter |
| `contrast` | `None` | contrast factor ; below 1 is lower, above 1 is higher |
| `font` | `None` | PIL font or path to a font (TrueType, OpenType or PIL bitmap font) for computing the density of the characters ; `None` means Pillow's default font |
| `charset` | `".,*@%#/( "` | characters to be used, in any order |
| `strip` | `False` | whether the leading and trailing blank lines are removed |

The examples below use this image, named `smiley.png`: ![Smiley](img/smiley.png){ width="60" }

```pycon
>>> from asciistuff import Image
>>> i = Image("smiley.png", width=44, strip=True)
>>> print(i)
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

### Size

Setting either `width` or `height` changes the other one accordingly. Setting `size` changes both, whatever the aspect ratio:

```pycon
>>> i.width, i.height
(44, 31)
>>> i.height = 8
>>> i.width, i.height
(11, 8)
>>> print(i)
   /(((/
 ,*., ,.*,
 *,/. ./ *,
(/ (/ .( /(
(/ ,   , .(
,* ///// *,
 ,*.,.,.*.
   /(((/
```

### Characters

The characters are sorted by density, computed with the font. The densest ones are used for the darkest pixels:

```pycon
>>> i.charset
'@%#*(/., '
>>> i.charset = " .:oO0"
>>> i.charset
'0Oo:. '
>>> print(i)
   .:::.
 .o.   .o.
 o :. .: o
:: :: .: .:
::       .:
 o .:.:: o
 .o.....o.
   :::::
```

### Brightness and contrast

Use these when the result lacks details, e.g. `Image("photo.jpg", contrast=1.5)`. Successive changes are multiplicative:

```pycon
>>> i.brightness = 1.2
>>> i.brightness = 1.2
>>> round(i.brightness, 2)
1.44
```

!!! tip "Dark terminals"
    
    Dark pixels give dense characters, which look bright in a terminal with a dark background. If the result looks like a negative, invert the image first:
    
    ```python
    from PIL import Image as PILImage, ImageOps
    
    ImageOps.invert(PILImage.open("smiley.png").convert("RGB")).save("inverted.png")
    ```

## `Lolcat`

A text with rainbow colors, like the [lolcat](https://github.com/busyloop/lolcat) program.

| Option | Default | Description |
|--------|---------|-------------|
| `text` | *required* | text or any other object |
| `mode` | depends on the terminal | number of colors: `8`, `16` or `256` |
| `spread` | `3.` | how far a color spreads along a line ; the higher, the smoother |
| `freq` | `.1` | how fast the colors change ; the higher, the faster |
| `seed` | `None` | starting point in the rainbow ; `0` means a random one, `None` continues from the previous text |

```python
from asciistuff import Banner, Lolcat

print(Lolcat(Banner("Test"), spread=1))
```

![Rainbow-colored banner](img/lolcat-example.png)

Set `seed` for always getting the same colors:

```pycon
>>> from asciistuff import Lolcat
>>> str(Lolcat("Hi", seed=1, mode=256))
'\x1b[38;5;154mH\x1b[38;5;154mi\n\x1b[0m'
```

The text styles and colors that the text already has are removed.

## `Quote`

A quote in italic, between double quotes, with its author dimmed and aligned to the right.

| Option | Default | Description |
|--------|---------|-------------|
| `quote` | *required* | text of the quote |
| `source` | `"unknown"` | author of the quote |
| `width` | terminal width | maximum width in characters, including the margins |
| `margin` | `.1` | part of the width to be left as the margin on each side, from 0 to .5 (excluded) |
| `cowsay` | `None` | name of the [character](characters.md) that says the quote, or a tuple with its name and a dictionary of options |

```pycon
>>> from asciistuff import Quote
>>> print(Quote("Errors should never pass silently.", "Tim Peters"))
"Errors should never pass silently.",
                           Tim Peters
```

Long quotes are wrapped:

```pycon
>>> text = "There should be one-- and preferably only one --obvious way to do it."
>>> print(Quote(text, "Tim Peters", width=50))
"There should be one-- and
preferably only one --obvious way
to do it.",
                       Tim Peters
```

A character can say the quote, here with [options](#eyes-thoughts-and-tongue):

```pycon
>>> print(Quote("Now is better than never.", "Tim Peters", cowsay="bee"))
 ______________________________
/ "Now is better than never.", \
\                   Tim Peters /
 ------------------------------
    \
     \       __   __
      \     (  \ /  )
         ____\_|_|_/___
        / oo |##|  |##| \
        \    |##|  |##| />-
         \___|__|__|__|/
           '    '    '
>>> print(Quote("Now is better than never.", "Tim Peters", cowsay=("snail", {'eyes': "tired", 'thoughts': True})))
 ______________________________
( "Now is better than never.", )
(                   Tim Peters )
 ------------------------------
     o    -  -
      o    \/     .---.
          (  \   / .-. \
           \  \ | ( @ ) |
            \  \_\ '-' /__
             \____________>
```

With `cowsay="random"`, the character changes each time that the quote is displayed.
