# How it works

This page explains the main algorithms, for understanding the results or contributing. Each object is a class with its own module in `src/asciistuff/`.

## Choosing a font

`banner.py` renders the text with [PyFiglet](https://github.com/pwaller/pyfiglet). Fonts have very different sizes, so a font has to be checked against the text:

1. The font must be part of the font set and exist in PyFiglet.
2. The text must be rendered with it, without exceeding the width.
3. Unless `multiline` is set, the result must not be higher than 1.5 times a single letter. Otherwise, it means that the text was split on multiple lines.

If a check fails, the font is discarded for this text. With a random font or `autofont`, another one is tried until one suits or none is left, which raises a `ValueError`. Changing the text starts over with all the fonts.

Beforehand, a text whose length (or longest word, with `multiline`) exceeds half the width is refused, as nearly all the fonts need at least 2 characters per letter. This saves rendering it with every font.

## Drawing a character

`cowsay/cowacter.py` draws the bubble around the wrapped text, then the character. Each character is a text file in `cowsay/characters/`, with placeholders for the eyes, the tongue and the line that comes from the bubble. For instance, `duck.txt`:

```text
    {thoughts}
     {thoughts}     __
      {thoughts}  _( {left})
        <__  \______
           \        )>
            \______/
          ~~~~~~~~~~~~~
```

[Contributing](contributing.md#adding-a-cowsay-character) describes the placeholders.

## Converting an image

`image.py` works as follows:

1. The characters are sorted by density: each one is drawn with the font and its black pixels are counted.
2. The image is resized to one pixel per character. As a character is higher than wide, the height is reduced by the ratio of the font's `X`.
3. The image is converted to shades of gray and each pixel is replaced with the character of the matching density, from the densest (black) to the lightest (white).

This is adapted from [pyasciigen](https://github.com/ajalt/pyasciigen).

## Computing rainbow colors

`lolcat.py` computes the red, green and blue values of each character with three sine waves, shifted by a third of a period. The position on the waves depends on the line and the column: `freq` sets the speed along the waves and `spread` slows it down along the columns, which gives diagonal stripes.

The color is then converted to the closest one that the terminal supports, depending on `mode`. A counter, shared by all the objects, keeps the position so that the next text continues the rainbow, unless `seed` is set.

This is adapted from [lolcat](https://github.com/tehmaze/lolcat).

## Rendering an ASCII file

`file.py` renders each section on its own, in this order:

1. The lines are aligned to the terminal's width. Escape codes (colors, italic, ...) are not counted, as they take no space.
2. The text color is applied. The text styles of the content are removed first if the text color is `lolcat` or if one of the colors is `random`.
3. The background color is applied, including to the spaces added by the alignment.

The colors are reset after each section.
