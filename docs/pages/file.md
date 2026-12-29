# ASCII file format

An ASCII file (`.asc`) is a text file that holds one or more ASCII arts, called *sections*, with their style. It allows to prepare the welcome screen of a tool once, edit it by hand if needed and display it anywhere.

```text
.section: title[adjust=center,fgcolor=lolcat]
 _____       _   
|_   _|__ __| |_ 
  | |/ -_|_-<  _|
  |_|\___/__/\__|

.section: footer[adjust=right]
version 1.0
```

## Format

- A section starts with a header, `.section: ` followed by a name and, optionally, its style between square brackets.
- Everything up to the next header, or the end of the file, is the content of the section. It is displayed as is.
- The content before the first header, if any, belongs to a section named `main`, with no style. A plain text file is therefore a valid ASCII file.

A name can only contain letters, digits, `-` and `_`. Examples of valid headers:

```text
.section: title
.section: quote[bgcolor=blue]
.section: logo[adjust=left,fgcolor=random]
```

### Style

| Parameter | Values | Description |
|-----------|--------|-------------|
| `adjust` | `left`, `center`, `right` | alignment of each line in the terminal |
| `fgcolor` | color name, `random`, `lolcat` | color of the text |
| `bgcolor` | color name, `random` | color of the background |

`random` sets a random color for each character and `lolcat` applies [rainbow colors](objects.md#lolcat). The color names are `black`, `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`, `white`, their light variants (`lightblack_ex`, `lightred_ex`, `lightgreen_ex`, ...) and `reset`, the default color of the terminal.

![Examples of styles](img/styles.png)

## `AsciiFile`

This class creates, loads, changes and saves ASCII files. It works like a dictionary whose keys are the names of the sections.

### Creating a file

```pycon
>>> from asciistuff import AsciiFile, Banner, Quote
>>> f = AsciiFile()
>>> f['title'] = Banner("Test", font="small")
>>> f['quote', {'adjust': "right", 'fgcolor': "cyan"}] = Quote("A nice quote", "me")
>>> print(f)
                                _____       _
                               |_   _|__ __| |_
                                 | |/ -_|_-<  _|
                                 |_|\___/__/\__|


                                                                 "A nice quote",
                                                                              me
```

The style is optional and follows the name of the section. The content can be a text or any [object](objects.md).

!!! note "Default style"
    
    A section set this way is centered by default. A section that comes from a file or that is added with `+=` has no style, unless its header defines one.

### Saving and loading

```pycon
>>> f.save("test.asc")
>>> print(open("test.asc").read())
.section: title[adjust=center]
 _____       _
|_   _|__ __| |_
  | |/ -_|_-<  _|
  |_|\___/__/\__|


.section: quote[adjust=right,fgcolor=cyan]
"A nice quote",
             me
>>> g = AsciiFile("test.asc")
>>> list(g.sections)
['title', 'quote']
```

The `.asc` extension is added if it is missing. Text styles, such as the italic of the quote, are saved too. The objects are saved as text: a banner loaded from a file cannot be changed to another font.

### Getting a section

A section is returned with its style. `get` returns a default value if the section does not exist:

```pycon
>>> content, style = f['title']
>>> print(content)
 _____       _
|_   _|__ __| |_
  | |/ -_|_-<  _|
  |_|\___/__/\__|
>>> style
{'adjust': 'center'}
>>> f.get('missing') is None
True
```

`items` iterates over all the sections:

```pycon
>>> for name, content, style in f.items():
...     print(name, style)
...
title {'adjust': 'center'}
quote {'adjust': 'right', 'fgcolor': 'cyan'}
```

### Changing a section

```pycon
>>> f['title', {'adjust': "left"}] = Banner("New", font="small")
>>> f.param('quote', 'adjust', "left")
>>> print(f)
 _  _
| \| |_____ __ __
| .` / -_) V  V /
|_|\_\___|\_/\_/


"A nice quote",
             me
```

A bad parameter or value raises a `ValueError`:

```pycon
>>> f.param('quote', 'adjust', "top")
Traceback (most recent call last):
  [...]
ValueError: Bad parameter value [left|center|right]
```

### Adding and removing sections

A dictionary adds sections. Its keys can include the style, as in a header. Any other content is added at the end of the section `main`:

```pycon
>>> f = AsciiFile()
>>> f += {'footer[adjust=right]': "version 1.0"}
>>> f += "First line"
>>> f += "Second line"
>>> f['main']
('First line\nSecond line', {})
>>> list(f.sections)
['footer', 'main']
>>> f -= 'footer'
>>> del f['main']
>>> list(f.sections)
[]
```

### Reference

| Attribute or method | Description |
|---------------------|-------------|
| `path` | path of the last loaded or saved file, `None` if there is none |
| `sections` | names of the sections |
| `text` | rendered text ; setting it replaces all the sections with those of the given text, in the ASCII file format |
| `get(section, default=None)` | content and style of a section, or `default` |
| `items()` | iterator over the name, content and style of each section |
| `load(path=None)` | load a file (default: `path`) |
| `param(section, param, value)` | set a style parameter of an existing section |
| `save(path=None)` | save to a file (default: `path`) |

`str(f)` is the rendered text and `repr(f)` is the content as it is saved.
