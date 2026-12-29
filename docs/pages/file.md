# ASCII file format

A small file format named `.asc` represents ASCII arts in *sections*, suitable for styling.


## `AsciiFile`

An *ASCII File* is defined using the `AsciiFile` class. Its only argument is `path` and defaults to `None` (if defined, it allows to immediately load content from a file). The class mostly behaves as a dictionary, supporting a getter/setter but also a few operators. Its string representation provides the rendering while saving to a file will produce a format with section headers holding the styling parameters.

**Adding/Getting sections**

The class, regarding its sections, acts as a dictionary, supporting a getter/setter but also a few operators:

- Setting an item:

        >>> from asciistuff import *
        >>> f = AsciiFile()
        >>> f['title'] = Banner("TEST")
        >>> f['myquote', {'adjust': "right"}] = Quote("A nice quote", "me")
    
- Getting an item (returns section's text and dictionary of parameters):

        >>> f['title']
        ( ___                          ___        
        -   ---___-   ,- _~,   -_-/  -   ---___- 
           (' ||     (' /| /  (_ /      (' ||    
          ((  ||    ((  ||/= (_ --_    ((  ||    
         ((   ||    ((  ||     --_ )  ((   ||    
          (( //      ( / |    _/  ))   (( //     
            -____-    -____- (_-_-       -____-  
                                                 
                                                 
        , {'adjust': 'center'})
        >>> f['myquote']
        ("A nice quote",
                     me, {'adjust': 'right'})

- Adding/replacing a section (if no section specified, the text is added to "`main`"):

        >>> f += Banner("test2")
        >>> print(f['main'][0])
                                        ####    
        ####### # ####  ###### ####### ##  ##   
        ##   ## #   ## ##   ## ##   ## ##  ##   
           #    #      ##         #      ###    
           #   ## ##    #####     #     ##      
           ##  ##           ##    ##   ##  ##   
           ##  ##  ### ##   ##    ##   ######   
           ##  ## ###  ### ##     ##            
        
        >>> f += {'test': Banner("test3")}
        >>> print(f['test'][0])
          #                    #     ####  
         ####    ###    ####  ####       # 
          #     #####  ###     #      ###  
          #     #        ###   #         # 
           ##    ###   ####     ##   ####  
                                           

- Removing a section (using `del` or the subtraction operator):

        >>> f -= "test"
        >>> del f['main']


**Section headers**

Each section, in its final string representation, has the following format:

        .section: {name}[{styling_parameters}]

Examples:

- `.section: title`
- `.section: quote[bgcolor=blue]`
- `.section: logo[fgcolor=lolcat]`
- `.section: logo[adjust=left,fgcolor=random]`

A section name can only contain letters, digits, "`-`" and "`_`". The styling parameters are:

| Parameter | Values |
|-----------|--------|
| `adjust`  | `left`, `center`, `right` |
| `bgcolor` | `random` or a color name |
| `fgcolor` | `lolcat`, `random` or a color name |

The color names are `black`, `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`, `white`, `reset` and the light variants (`lightblack_ex`, `lightred_ex`, ...).

!!! note "Default style"
    
    A section set from Python (`f['title'] = ...`) is centered by default, and this is written to the file when saving. A section that comes from a file or that is added with `+=` has no styling unless its header defines some.

By default, when not specifying a section from the beginning of the file, the default section name is "`main`" and it has no styling.

**Attributes and methods**

The `AsciiFile` class has the following attributes:

- `path`: the path of the file last loaded or saved (`None` if there is none)
- `sections`: the names of the sections
- `text`: the rendered text ; setting it replaces all the sections with those of the given text, in the ASCII file format

This class has the following methods:

- `get`: similar to the `get` method of `dict` ; this returns the section or `default`'s value if the section does not exist
- `items`: iterate over sections ; this returns a 3-tuple with the section name, text and parameters
- `load`: load data from an ASCII file (default: `path`)
- `param`: set a styling parameter of an existing section, e.g. `f.param("title", "fgcolor", "red")`
- `save`: save the current data to an ASCII file (default: `path`) ; the `.asc` extension is added if missing

