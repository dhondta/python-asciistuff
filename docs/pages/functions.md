# Helper functions

These functions return a string, ready to be printed, for the most common uses.

| Function | Use |
|----------|-----|
| [`from_file`](#loading-an-ascii-file) | get the rendered content of an ASCII file |
| [`get_banner`](#getting-a-banner) | get a title, an ASCII file or an image, or a combination of these |
| [`get_quote`](#getting-a-quote) | get a random quote from a CSV file |

## Loading an ASCII file

`from_file(path)` reads a file in the [ASCII file format](file.md) and renders it:

```pycon
>>> from asciistuff import AsciiFile, Banner
>>> f = AsciiFile()
>>> f['title', {'adjust': "left"}] = Banner("Test", font="small")
>>> f.save("test.asc")
>>> from asciistuff import from_file
>>> print(from_file("test.asc"))
 _____       _
|_   _|__ __| |_
  | |/ -_|_-<  _|
  |_|\___/__/\__|
```

It is the same as `str(AsciiFile("test.asc"))`.

## Getting a banner

`get_banner` combines a title with the content of a file.

| Option | Default | Description |
|--------|---------|-------------|
| `text` | `None` | title, displayed as a [banner](objects.md#banner) with a random font |
| `path` | `None` | path to an ASCII file, an image or a folder |
| `img_ext` | `(".jpg", ".jpeg", ".png")` | extensions to be considered as images |
| `styles` | `{}` | [style](file.md#style) for each section, by name |

The result depends on `path`:

| `path` | Result |
|--------|--------|
| not set | the title alone |
| ASCII file | the content of the file, below the title if the file has no section named `title` |
| image | the title, then the image converted to text in a section named `logo` |
| folder | same as above, with a random ASCII file or image from this folder |
| folder with no such file, or file with another extension | the title alone |

It returns `None` if there is nothing to display. A `FileNotFoundError` is raised if `path` is an ASCII file or an image that does not exist.

`styles` applies to the sections that the function creates, `title` and `logo`. For `logo`, it also accepts `max_height`, the maximum number of lines of the image (default: 20):

```pycon
>>> from asciistuff import get_banner
>>> print(get_banner(path="smiley.png", styles={'logo': {'adjust': "left", 'max_height': 10}}))
    ,/((/.
  ,*(/../(*,
 .#.      ,#.
 #, #*  *% ,%
.#  //  /(  */
.*          */
 #, */,,/*  %
 .#, .//. ,#.
  ,*(.,,.(*.
    .((((.
```

## Getting a quote

`get_quote` returns a random quote from a CSV file.

| Option | Default | Description |
|--------|---------|-------------|
| `path` | `"quotes.csv"` | path to the CSV file |
| `style` | `{}` | [style](file.md#style) of the quote ; it also accepts `cowsay`, as for [`Quote`](objects.md#quote) |

The file shall have a header with the columns `quote` and `author`, in any order. Other columns and blank rows are ignored:

```csv
quote,author
Readability counts.,Tim Peters
```

```pycon
>>> from asciistuff import get_quote
>>> print(get_quote("quotes.csv"))
                             "Readability counts.",
                                         Tim Peters
>>> print(get_quote("quotes.csv", {'adjust': "left", 'cowsay': "crab"}))
 ________________________
/ "Readability counts.", \
\             Tim Peters /
 ------------------------
     \
      \  (\/)       (\/)
       \   \  o   o  /
            \_|___|_/
           /         \
          |  \_____/  |
           \         /
            '-------'
           /\ /\ /\ /\
```

A `ValueError` is raised if the file does not exist, has no quote or lacks a column, or if the chosen quote has characters that are not printable ASCII.
