# Cowsay characters

These characters can be used with [`Cowsay`](objects.md#cowsay), [`Quote`](objects.md#quote) and [`asciistuff cowsay`](cli/asciistuff.md#asciistuff-cowsay). Most of them come from the original [cowsay](https://github.com/cowsay-org/cowsay) program, the ones [below](#original-characters) were drawn for ASCIIstuff.

## List

From Python, `COWACTERS` holds the names:

```pycon
>>> from asciistuff import COWACTERS
>>> len(COWACTERS)
60
>>> import textwrap
>>> print(textwrap.fill(", ".join(COWACTERS), 80))
bat, beavis, bee, bongcow, budfrogs, bunny, cactus, cheese, cower, crab, daemon,
default, dragonandcow, duck, eyes, flamingsheep, ghost, ghostbusters, headincow,
hellokitty, kiss, kitty, koala, kosh, lukekoala, mechandcow, meow, milk,
moofasa, moose, mutilated, octopus, owl, python, ren, robot, rocket, satanic,
sheep, skeleton, small, snail, sodomized, squirrel, stegosaurus, stimpy,
supermilker, surgery, telebears, threeeyes, turkey, turtle, tux, udder, ufo,
vader, vaderkoala, whale, wizard, www
```

To see them all, run `asciistuff cowsay -l`.

!!! warning "Not safe for work"
    
    `bongcow`, `headincow`, `sodomized` and `telebears` are not safe for work. They are never chosen randomly, unless they are part of the given `cowacterset` or `-x` is set in the command line, but can still be used by name.

## Eyes

The eyes are either two characters or one of these names:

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

Some characters do not support the eyes or the tongue.

## Original characters

```text
 _____
< bat >
 -----
     \
      \   /\                 /\
       \ /  \___  /\_/\  ___/  \
        |       \( o o )/       |
        |   /\   \  ^  /   /\   |
         \_/  \_/ \___/ \_/  \_/

 _____
< bee >
 -----
    \
     \       __   __
      \     (  \ /  )
         ____\_|_|_/___
        / oo |##|  |##| \
        \    |##|  |##| />-
         \___|__|__|__|/
           '    '    '

 ________
< cactus >
 --------
    \       ____
     \     /    \
      \    |    |  _
        _  | oo | | |
       | | | -- | | |
       | |_|    |_| |
        \__      __/
           |    |
         __|____|__
         \________/
          \______/

 ______
< crab >
 ------
     \
      \  (\/)       (\/)
       \   \  o   o  /
            \_|___|_/
           /         \
          |  \_____/  |
           \         /
            '-------'
           /\ /\ /\ /\

 ______
< duck >
 ------
    \
     \     __
      \  _( o)
        <__  \______
           \        )>
            \______/
          ~~~~~~~~~~~~~

 _______
< ghost >
 -------
     \
      \     .-----.
       \   /       \
          |  o   o  |
          |    O    |
          |         |
          |  .   .  |
          '\/ \_/ \/'

 _________
< octopus >
 ---------
     \
      \     .-----.
       \   /       \
          |  o   o  |
           \   ~   /
         .-'| | | |'-.
        ( .-' | | '-. )
         '  .-' '-.  '
           (       )
            '     '

 _____
< owl >
 -----
     \
      \    ^_____^
       \  / o   o \
          \   v   /
          /(     )\
          \(:::::)/
        ====m===m====

 ________
< python >
 --------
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

 _______
< robot >
 -------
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

 ________
< rocket >
 --------
   \
    \      /\
     \    /  \
         |    |
         |(oo)|
         |    |
        /|    |\
       /_|____|_\
          /||\
          '||'
           ''

 _______
< snail >
 -------
     \    o  o
      \    \/     .---.
          (  \   / .-. \
           \  \ | ( @ ) |
            \  \_\ '-' /__
             \____________>

 __________
< squirrel >
 ----------
    \
     \             .--.
      \  /\_       /    \
        / o \     |  /\  |
       <_    \    |  \ | |
          \   \    \  \/ /
          / _  \___/  /
         ( (_@       /
          \__/__/___/

 _____
< ufo >
 -----
    \
     \       _____
      \     / o o \
          |       |
       ___|_______|____
      /   *    *    *   \
      \_________________/
           /   |   \
          /    |    \

 _______
< whale >
 -------
    \       \|/
     \    ___|_________
      \  /             \    |\_/|
        |  o            \___/  /
        |  ___                /
         \___________________/
       ~~~~~~~~~~~~~~~~~~~~~~~~~

 ________
< wizard >
 --------
    \        /\
     \      /  \
      \    / *  \
          /   *  \
        _/________\_
          | o  o |
          |      |
          (//||\\)
           \/||\/
             \/
```

See [Contributing](contributing.md#adding-a-cowsay-character) for adding a character.
