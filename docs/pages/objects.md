# ASCII objects

Multiple objects can be defined:

- `Banner`: This is a specially formatted text, e.g. for displaying the name of a tool in a nice fashion.
- `Cowsay`: This wraps the text into an ASCII art using a [*cowsay*](https://linux.die.net/man/1/cowsay) character.
- `Image`: This allows to represent a JPG/PNG image as a text.
- `Lolcat`: This colors a text, or any other object, like a rainbow.
- `Quote`: This allows to format a quote as an italic text framed by double quotes and showing the name of its author.

## `Banner`

This object has the following options:

- `text` (string ; required): text to be displayed
- `width` (integer ; default is the terminal size): desired width in characters
- `font` (string ; default is `None`, meaning a randomly chosen font): name of a custom font ; the available font names are stored in `fonts.txt`, provided with the package
- `multiline` (boolean ; defaults to `False`): whether the output should be accepted even if the text is generated on multiple lines
- `autofont` (boolean ; defaults to `False`): automatically choose a replacement font when the given one does not suit, e.g. if `multiline` is `False` and the output has multiple lines ; otherwise, a `ValueError` is raised
- `fontset` (list ; defaults to `FONTS`, all the available fonts): font names to choose from

The following example shows attributes and methods' outputs as it appears using Idle-Python:

```
>>> from asciistuff import Banner
>>> b = Banner("MyText")
>>> b.font
'xcour'
>>> print(b)
                                   
                                   
                              #    
#   #       #####             #    
## ## ## ## # # #  ##  ## ## ####  
# # #  #  #   #   #  #  # #   #    
# # #  #  #   #   ###    #    #    
#   #  #  #   #   #     # #   #  # 
## ##   ##   ###   ### ## ##   ##  
        #                          
      ##                           

>>> b.refactor()
>>> print(b)
  ^    ^    ^    ^    ^    ^  
 /M\  /y\  /T\  /e\  /x\  /t\ 
<___><___><___><___><___><___>

>>> Banner.font_exists("does_not_exist")
False
>>> Banner.font_exists("xcour")
True
>>> b.font = "stacey"
>>> b.font = "does_not_exist"
Traceback (most recent call last):
  [...]
ValueError: Bad font name
>>> 
```

!!! note "Available fonts"
    
    The list of fonts with examples can be found [here](https://www.figlet.org/cgi-bin/fontdb.cgi).

## `Cowsay`

This object has the following options:

- `text` (string ; required): text to be displayed
- `width` (integer ; default is the terminal size): desired width in characters
- `cowacter` (string ; default is `None`, meaning a randomly chosen character, like "`random`"): the Cowsay character to be used
- `autocowacter` (boolean ; defaults to `False`): automatically choose a replacement character when the given one does not suit
- `cowacterset` (list ; defaults to `COWACTERS`, all the available characters): characters to choose from
- `eyes` (string ; defaults to "`default`"): the 2 characters to be used as the eyes, or one of the names from the table below
- `thoughts` (boolean ; defaults to `False`): make the character think instead of speak
- `tongue` (boolean ; defaults to `False`): make the character stick its tongue out

The last three options are available in the attribute `options`. Some characters do not support `eyes` or `tongue`.

The names for `eyes` are:

| Name | Eyes |
|------|------|
| `default` | `oo` |
| `borg` | `==` |
| `crying` | `TT` |
| `dead` | `xx` |
| `greedy` | `$$` |
| `happy` | `^^` |
| `paranoid` | `@@` |
| `sleepy` | `~~` |
| `stoned` | `**` |
| `tired` | `--` |
| `wink` | `o-` |
| `wired` | `OO` |
| `young` | `..` |

The available characters are: `bat`, `beavis`, `bee`, `bongcow`, `budfrogs`, `bunny`, `cactus`, `cheese`, `cower`, `crab`, `daemon`, `default`, `dragonandcow`, `duck`, `eyes`, `flamingsheep`, `ghost`, `ghostbusters`, `headincow`, `hellokitty`, `kiss`, `kitty`, `koala`, `kosh`, `lukekoala`, `mechandcow`, `meow`, `milk`, `moofasa`, `moose`, `mutilated`, `octopus`, `owl`, `python`, `ren`, `robot`, `rocket`, `satanic`, `sheep`, `skeleton`, `small`, `snail`, `sodomized`, `squirrel`, `stegosaurus`, `stimpy`, `supermilker`, `surgery`, `telebears`, `threeeyes`, `turkey`, `turtle`, `tux`, `udder`, `ufo`, `vader`, `vaderkoala`, `whale`, `wizard`, `www`.

!!! note "Random choice"
    
    Some characters are not safe for work (`bongcow`, `headincow`, `sodomized` and `telebears`). They are never chosen randomly, unless they are part of the given `cowacterset`, but can still be used by name.

The following example shows attributes and methods' outputs as it appears using Idle-Python:

```
>>> from asciistuff import Cowsay
>>> c = Cowsay("MyText", cowacter="default")
>>> c
 ________ 
< MyText >
 -------- 
     \   ^__^
      \  (oo)\_______
         (__)\       )\/\
             ||----w |
             ||     ||
>>> c.cowacter = "ghostbusters"
>>> c
 ________ 
< MyText >
 -------- 
          \
           \
            \          __---__
                    _-       /--______
               __--( /     \ )XXXXXXXXXXX\v.
             .-XXX(   O   O  )XXXXXXXXXXXXXXX-
            /XXX(       U     )        XXXXXXX\
          /XXXXX(              )--_  XXXXXXXXXXX\
         /XXXXX/ (      O     )   XXXXXX   \XXXXX\
         XXXXX/   /            XXXXXX   \__ \XXXXX
         XXXXXX__/          XXXXXX         \__---->
 ---___  XXX__/          XXXXXX      \__         /
   \-  --__/   ___/\  XXXXXX            /  ___--/=
    \-\    ___/    XXXXXX              '--- XXXXXX
       \-\/XXX\ XXXXXX                      /XXXXX
         \XXXXXXXXX   \                    /XXXXX/
          \XXXXXX      >                 _/XXXXX/
            \XXXXX--__/              __-- XXXX/
             -XXXXXXXX---------------  XXXXXX-
                \XXXXXXXXXXXXXXXXXXXXXXXXXX/
                  ""VXXXXXXXXXXXXXXXXXXV""
>>> c.cowacter = "bunny"
>>> c.options['thoughts'] = True
>>> c
 ________ 
( MyText )
 -------- 
  o
   o   \
        \ /\
        ( )
      .( o ).
```

## `Image`

This object has the following options:

- `path` (string ; required): path to the image
- `width` (integer ; default is the terminal size): desired width in characters
- `font` (string or PIL font ; defaults to `None`, meaning `ImageFont.load_default()`): path to a custom font (TrueType, OpenType or PIL bitmap font), used to compute the density of the characters
- `brightness` (float ; defaults to `None`, meaning unchanged ; `<1` is darker, `>1` is brighter): image's brightness, used to setup original image using `ImageEnhance.Brightness`
- `contrast` (float ; defaults to `None`, meaning unchanged ; `<1` is lower, `>1` is higher): image's contrast, used to setup original image using `ImageEnhance.Contrast`
- `charset` (string ; defaults to '`.,*@%#/( `'): character set for the ASCII art (will be sorted and used by pixel density)
- `strip` (boolean ; defaults to `False`): remove the leading and trailing blank lines

Successive changes of `brightness` and `contrast` are multiplicative.

The following example shows attributes and methods' outputs as it appears using Idle-Python:

```
>>> from asciistuff import Image
>>> i = Image("hello.png")
>>> i
@@@@@@@@@@@@@@@@@@@@@@@ /   @@@@@@@@@%*,,,,,,,*#@@@@@@@@@   *@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@    @@@@@@/,.                    ../#@@@@@@  @@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@  @@@@#,.      .,/**(%%%####%%((/,.      .,*@@@  @@@@@@@@@@@@@
@@@@@@@@@@@@@@@  @@@,.    .,*%%###%(**//,,,,,/**(%####%(*,    ,%@@ @@@@@@@@@@@@
@@@@@@@@@@@@@  @@/.   ./(###%*,..                   .,/(%##%/   .#@ @@@@@@@@@@@
@@@@@@@@@@@@/@@,.  .(##%*,.                               ,*##*  .,@@@@@@@@@@@@
@@@@@@@@@@@ @(.  ,%@#/.                                      *@#,  .@@ @@@@@@@@
@@@@@@@@@@ @,.  (@%,                                          .%@*  .@  @@@@@@@
@@@@@@@@@ @,  ,#@*                           .%/                *@(  ,@ @@@@@@@
@@@@@@@@ @.  *@%.                      .#(   ,@(                 *@*  ,@ @@@@@@
@@@@@@@ @,  *@%   ..                   .@%   .@(                  %@,  *@ @@@@@
@@@@@@ @/  /@%    %#                    %#   .@%     ,((*.        .##. .@ @@@@@
@@@@@@ @. .@#.    *@,                   *@.   #%    *@%*%@(        (@, .@ @@@@@
@@@@@ @/  (@/     .@(           /##%,   /@,   %#   *@/   *@*       *@. .@ @@@@@
@@@@@ @. .@#       %@(###*.    (#/.(@/  ,@/   (@.  %#    .@%       (@, .@ @@@@@
@@@@ @@. /@*       *@%,./@#.  (@//*%@@, .@*   /@,  %#    *@/       %@. ,@ @@@@@
@@@@ @@. *@*       /@/   .@% ,@#%%*/..   @%   ,@*  /@(.,%@(        ##  ,@ @@@@@
@@@@ @@. /@*       .@(    (@./@/         ##   .@%   /###%,        /@*  (@ @@@@@
@@@@@ @. ,@%        @%    ,@*/@/         %@.   #@.               .##. .@ @@@@@@
@@@@@ @, .##.       ##    .@% %@((%#%,   *@/   ,*.              .#@, .*@ @@@@@@
@@@@@ @*  /@(       #@.    ##  ,*(*,.    ,@%                   /@#,  ,@ @@@@@@@
@@@@@@ @,  %@,      ,/     (@.            **                 ,#@(  .,@ @@@@@@@@
@@@@@@  %. .##,            /#/                             /%@(.  .(@ @@@@@@@@@
@@@@@@@ @/  .%@*            .                           ,(#@(.  ./@@ @@@@@@@@@@
@@@@@@@@ @/.  /##*                                  ./(##(,   ./@@  @@@@@@@@@@@
[...]
>>> i.charset
'@#%(*/,. '
>>> i.charset = "@#¼½^([()\\"
>>> i
@@@@@@@@@@@@@@@@@@@@@@@^(^^^@@@@@@@@@½¼)))))))¼#@@@@@@@@@^^^¼@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@^^^^@@@@@@()\^^^^^^^^^^^^^^^^^^^^\\(#@@@@@@^^@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@^^@@@@#)\^^^^^^\)(¼¼[½½½####½½[[()\^^^^^^\)¼@@@^^@@@@@@@@@@@@@
@@@@@@@@@@@@@@@^^@@@)\^^^^\)¼½½###½[¼¼(()))))(¼¼[½####½[¼)^^^^)½@@^@@@@@@@@@@@@
@@@@@@@@@@@@@^^@@(\^^^\([###½¼)\\^^^^^^^^^^^^^^^^^^^\)([½##½(^^^\#@^@@@@@@@@@@@
@@@@@@@@@@@@(@@)\^^\[##½¼)\^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^)¼##¼^^\)@@@@@@@@@@@@
@@@@@@@@@@@^@[\^^)½@#(\^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^¼@#)^^\@@^@@@@@@@@
@@@@@@@@@@^@)\^^[@½)^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\½@¼^^\@^^@@@@@@@
@@@@@@@@@^@)^^)#@¼^^^^^^^^^^^^^^^^^^^^^^^^^^^\½(^^^^^^^^^^^^^^^^¼@[^^)@^@@@@@@@
@@@@@@@@^@\^^¼@½\^^^^^^^^^^^^^^^^^^^^^^\#[^^^)@[^^^^^^^^^^^^^^^^^¼@¼^^)@^@@@@@@
@@@@@@@^@)^^¼@½^^^\\^^^^^^^^^^^^^^^^^^^\@½^^^\@[^^^^^^^^^^^^^^^^^^½@)^^¼@^@@@@@
@@@@@@^@(^^(@½^^^^½#^^^^^^^^^^^^^^^^^^^^½#^^^\@½^^^^^)[[¼\^^^^^^^^\##\^\@^@@@@@
@@@@@@^@\^\@#\^^^^¼@)^^^^^^^^^^^^^^^^^^^¼@\^^^#½^^^^¼@½¼½@[^^^^^^^^[@)^\@^@@@@@
@@@@@^@(^^[@(^^^^^\@[^^^^^^^^^^^(##½)^^^(@)^^^½#^^^¼@(^^^¼@¼^^^^^^^¼@\^\@^@@@@@
@@@@@^@\^\@#^^^^^^^½@[###¼\^^^^[#(\[@(^^)@(^^^[@\^^½#^^^^\@½^^^^^^^[@)^\@^@@@@@
@@@@^@@\^(@¼^^^^^^^¼@½)\(@#\^^[@((¼½@@)^\@¼^^^(@)^^½#^^^^¼@(^^^^^^^½@\^)@^@@@@@
@@@@^@@\^¼@¼^^^^^^^(@(^^^\@½^)@#½½¼(\\^^^@½^^^)@¼^^(@[\)½@[^^^^^^^^##^^)@^@@@@@
@@@@^@@\^(@¼^^^^^^^\@[^^^^[@\(@(^^^^^^^^^##^^^\@½^^^(###½)^^^^^^^^(@¼^^[@^@@@@@
@@@@@^@\^)@½^^^^^^^^@½^^^^)@¼(@(^^^^^^^^^½@\^^^#@\^^^^^^^^^^^^^^^\##\^\@^@@@@@@
[...]
>>> i.contrast = .5
>>> i
@@@@@@@@@@@@@@@@@@@@@@@^()^^@@@@@@@@@[¼¼¼¼¼¼¼¼¼½@@@@@@@@@^^(¼@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@@^(^@@@@@#¼((()))))))))))))))))))((¼½@@@@@@(@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@¼^@@@@½¼(()))))((¼¼[[[½½½½½½½[[[¼(())))))((¼@@@(@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@¼^@@#¼())))((¼[½½½½[[[¼¼¼((((¼¼¼¼[½½½½½[[¼()))((½@@^@@@@@@@@@@@@
@@@@@@@@@@@@@^^@@¼()))(¼[½½½[¼¼(())))))))))))))))))((¼¼[[½½½¼)))(½@(@@@@@@@@@@@
@@@@@@@@@@@@(@@¼())([½½½[(()))))))))))))))))))))))))))))))([½½¼))(¼@@@@@@@@@@@@
@@@@@@@@@@@(@[())([#½¼()))))))))))))))))))))))))))))))))))))(¼½½())(@@@@@@@@@@@
@@@@@@@@@@^@¼())[#½¼))))))))))))))))))))))))))))))))))))))))))([#¼))(@^@@@@@@@@
@@@@@@@@@^@())(½#¼))))))))))))))))))))))(()))([¼))))))))))))))))[#[))(@(@@@@@@@
@@@@@@@@^@())¼#½())))))))))))))))))))))(½[)))(#[)))))))))))))))))[#¼))¼@^@@@@@@
@@@@@@@¼@())¼#[))((()))))))))))))))))))(½[)))(½[))))))))))))))))))[#()(¼@^@@@@@
@@@@@@^@¼))¼#[))))½½()))))))))))))))))))½½())(½[)))))([[¼())))))))(½½()(@^@@@@@
@@@@@@^@()(#½())))¼#¼)))))))))))))()))))[½()))½½))))¼#[¼[½[))))))))[#()(@^@@@@@
@@@@@^@¼))[#¼)()))(#[))())))))))¼½½½()))¼#()))½½())¼#¼)))¼#¼)))))))[#()(@^@@@@@
@@@@@^@()(#½)))))))½½[½½½[())))[½¼([½¼))(#¼)()[½())½½))()(½[)))))))[#()(@^@@@@@
@@@@@@½()¼#¼)))))))[#[((¼½½())[#¼¼¼[½½()(#¼)()¼#())[½))))[#¼)))))))[½()(@^@@@@@
@@@@@@½()¼#¼)))))))¼#¼)))(#[)(#½½[[¼(())(½[)()(#¼))¼#[(([#[))))))))½½))¼@^@@@@@
@@@@@@#()¼#[)))))))(#[))()[#(¼#¼)))))))))½½)))(½[)))¼½½½[())))))()¼#¼)([@^@@@@@
@@@@@^@()(#[)))))))(½[))))¼#¼¼#¼)))(())))[½()))½#())))())))))))()(½½()(@^@@@@@@
@@@@@^@()(½½()))))))½½))))(½[)[#[[[½½()()¼#¼)()¼¼())))))))))))))(½#¼)([@^@@@@@@
[...]
```

## `Lolcat`

This object has the following options:

- `text` (string or any other object ; required): text to be colored
- `mode` (`8`, `16` or `256` ; default depends on the terminal, usually `256`): color mode to be used
- `spread` (positive float ; default is `3.`): rainbow spread factor
- `freq` (positive float ; default is `.1`): rainbow colors frequency
- `seed` (integer ; default is `None`, meaning that the colors continue from the last rendered object): starting point in the rainbow ; `0` means random

The following example shows attributes and methods' outputs as it appears using a terminal:

![](img/lolcat-example.png)

## `Quote`

This object has the following options:

- `quote` (string ; required): quote to be displayed
- `source` (string ; default to '`unknown`'): quote's source/author
- `width` (integer ; default is the terminal size): desired text width in characters
- `margin` (float ; defaults to `.1`): value (belongs to [0, .5[) for symmetrical left/right margins
- `cowsay` (string or tuple ; defaults to `None`, meaning no cowsay): cowsay character (cowacter) to be considered or a tuple with the character and a dictionary of options, e.g. `("default", {'thoughts': True})`

The following example shows attributes and methods' outputs as it appears using Idle-Python (note that, using Idle, text does not appear as italic):

```
>>> from asciistuff import Quote
>>> q = Quote("A nice quote", "John Doe")
>>> q 
"A nice quote",
       John Doe
>>> q = Quote("A nice quote", "John Doe", cowsay="random")
>>> q
 _________________ 
/ "A nice quote", \
\        John Doe /
 ----------------- 
     \
      \  (__)  
         (\/)  
  /-------\/    
 / | 666 ||    
*  ||----||      
   ~~    ~~
>>> q
 _________________ 
/ "A nice quote", \
\        John Doe /
 ----------------- 
     \   ^__^
      \  (oo)\_______
         (__)\       )\/\
           ||----w |
           ||     ||
```
