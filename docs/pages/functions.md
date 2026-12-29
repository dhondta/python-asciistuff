# Helper functions

A few helper functions are available for loading ASCII arts.

## Command-line tool

### `asciistuff`

The `asciistuff` command displays an ASCII file. The `.asc` extension can be omitted:

```sh
asciistuff test.asc
```

![](img/asciistuff-script.png)

### `asciistuff cowsay`

The `cowsay` subcommand displays a message with a [Cowsay character](objects.md#cowsay):

```sh
asciistuff cowsay Hello world                   # default character
asciistuff cowsay -c robot -e happy Hello       # choose the character and its eyes
asciistuff cowsay -r -t Hello                   # random character that thinks
fortune | asciistuff cowsay -c owl              # read the message from the standard input
asciistuff cowsay -l                            # list the characters ; -E lists the eyes
```

The characters and eyes that are not safe for work are only listed or randomly chosen with `-x`.

!!! note "Coming from `cowpy`"
    
    ASCIIstuff no longer depends on [`cowpy`](https://github.com/jeffbuttars/cowpy), hence it does not install its command anymore. The subcommand supports the same options, except `--copy`, so that an alias can replace it: `alias cowpy="asciistuff cowsay"`.

!!! note "File named `cowsay.asc`"
    
    As `cowsay` is a subcommand, the extension is required for displaying a file with this name: `asciistuff cowsay.asc`.

## Loading an ASCII file

The function `from_file` is a shortcut to read a `.asc` file and render it as a string.

```
>>> import asciistuff
>>> print(asciistuff.from_file("test.asc"))
###  ###   ##  ###  
 #   #    #     #   
 #   ##    #    #   
 #   #      #   #   
 #   ###  ##    #   
                    

                                                        "[3mA nice quote[0m",
                                                                     [2mme[0m
                                                                               
```

## Getting a banner

The function `get_banner` is a shortcut to make an ASCII art consisting of a banner text and a logo or what is defined in the given ASCII file. By default, any file with the extension `.asc`, `.jpg`, `.jpeg` or `.png` is considered.

This function has the following options:

- `text` (string ; defaults to `None`, meaning no banner text): banner text to be displayed
- `path` (string ; defaults to `None`, meaning no additional items): path to a valid file (ASCII file or image) or folder in which a valid file should be searched for
- `img_ext` (tuple ; defaults to JPG and PNG extensions): list of Pillow-compatible image extensions
- `styles` (dictionary ; default is empty): [styling parameters](file.md) per section, for the sections `title` (the banner text) and `logo` (the image) ; `logo` also accepts `max_height`, the maximum height of the image in lines (default is `20`)

For instance, `get_banner("test", "logo.png", styles={'title': {'fgcolor': "lolcat"}, 'logo': {'max_height': 10}})`.

```
>>> import asciistuff
>>> print(asciistuff.get_banner("test"))
                                                                               
                                                                               
                               #              #                                
                              ####  ##   ### ####                              
                               #   #  # #     #                                
                               #   #### ##    #                                
                               #   #      ##  #                                
                               #   #       #  #                                
                                ##  ### ###    ##                              
                                                                               

>>> print(asciistuff.get_banner(path="."))
###  ###   ##  ###  
 #   #    #     #   
 #   ##    #    #   
 #   #      #   #   
 #   ###  ##    #   
                    

                                                        "[3mA nice quote[0m",
                                                                     [2mme[0m
                                                                               
```

Note that, in the first case, only a text is provided and its default style is centered. In the second case, no banner text is provided but a `.asc` file was found through a random selection in the current folder, holding a banner and a quote.


## Getting a quote

The function `get_quote` gets a random quote from a CSV file that should at least contain the columns "`author`" and "`quote`". Only printable ASCII characters are supported.

This function has the following options:

- `path` (string ; defaults to "`quotes.csv`"): path to the CSV file
- `style` (dictionary ; default is empty): [styling parameters](file.md) ; it also accepts `cowsay`, the cowsay settings of the [`Quote`](objects.md#quote) object

