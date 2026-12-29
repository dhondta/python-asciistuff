# Command-line tool

The package installs a single command, `asciistuff`. It either displays an ASCII file or runs a subcommand.

```console
$ asciistuff --help
usage: asciistuff [-h] [--version] ascii_file
       asciistuff {cowsay} ...

Display an ASCII file (.asc) or run a subcommand.

positional arguments:
  ascii_file  path to the ASCII file (the .asc extension can be omitted)

options:
  -h, --help  show this help message and exit
  --version   show program's version number and exit

subcommands (see 'asciistuff SUBCOMMAND --help'):
  cowsay                display a message said by a character
```

It can also be run as a module: `python -m asciistuff`.

## Displaying an ASCII file

Give the path to a file in the [ASCII file format](../file.md). For instance, with this file named `hello.asc`:

```text
.section: title[adjust=left,fgcolor=green]
 _  _     _ _     
| || |___| | |___ 
| __ / -_) | / _ \
|_||_\___|_|_\___/

.section: message[adjust=right]
Welcome to my tool
```

```console
$ asciistuff hello.asc
 _  _     _ _
| || |___| | |___
| __ / -_) | / _ \
|_||_\___|_|_\___/

                                                              Welcome to my tool
```

The extension can be omitted: `asciistuff hello`. In a terminal, the title is green.

An error is displayed, with an exit code of 2, if the file does not exist or has a bad format:

```console
$ asciistuff missing
usage: asciistuff [-h] [--version] ascii_file
       asciistuff {cowsay} ...
asciistuff: error: 'missing.asc' does not exist
```

!!! note "File named `cowsay.asc`"
    
    As `cowsay` is a subcommand, the extension is required for displaying a file with this name: `asciistuff cowsay.asc`.

## `asciistuff cowsay`

This subcommand displays a message said by a [character](../characters.md).

```console
$ asciistuff cowsay --help
usage: asciistuff cowsay [-h] [-c COWACTER | -r] [-e EYES] [-t] [-u] [-x] [-l]
                         [-L] [-E]
                         [message ...]

Display a message said by a character, in the fashion of cowsay.

positional arguments:
  message               message to be displayed (default: read from the
                        standard input)

options:
  -h, --help            show this help message and exit
  -c, --cowacter COWACTER
                        character to be used (case insensitive)
  -r, --random          choose a random character, with random options for
                        those not set
  -e, --eyes EYES       name of a pair of eyes (see --list-eyes) or the 2
                        characters to be used
  -t, --thoughts        make the character think instead of speak
  -u, --tongue          make the character stick its tongue out
  -x, --nsfw            include 'not safe for work' characters and eyes in the
                        lists and in the random choice
  -l, --list            list the available characters
  -L, --list-variations
                        list the available characters with all their
                        variations
  -E, --list-eyes       list the available eyes
```

### Message

The message is made of all the arguments, so quotes are only needed for characters that the shell interprets. Without argument, it is read from the standard input:

```console
$ asciistuff cowsay Hello world
 _____________
< Hello world >
 -------------
     \   ^__^
      \  (oo)\_______
         (__)\       )\/\
             ||----w |
             ||     ||
$ printf 'First line\nSecond line' | asciistuff cowsay
 _____________
/ First line  \
\ Second line /
 -------------
     \   ^__^
      \  (oo)\_______
         (__)\       )\/\
             ||----w |
             ||     ||
```

Line breaks are kept and long lines are wrapped to the width of the terminal.

### Character

`-c` chooses the character, `-e` its eyes, `-t` makes it think and `-u` makes it stick its tongue out:

```console
$ asciistuff cowsay -c robot -e happy Beep
 ______
< Beep >
 ------
     \       |
      \   ___|___
       \ |  ___  |
         | |^ ^| |
         |  ===  |
         |       |
         |_______|
        /|  :::  |\
       d |  :::  | b
         |_______|
          |_| |_|
$ asciistuff cowsay -t -u -e "><" Hmm
 _____
( Hmm )
 -----
     o   ^__^
      o  (><)\_______
         (__)\       )\/\
          U  ||----w |
             ||     ||
```

The eyes are either two characters or one of these names:

```console
$ asciistuff cowsay --list-eyes
default: oo
borg: ==
crying: TT
dead: xx
greedy: $$
happy: ^^
paranoid: @@
sleepy: ~~
tired: --
wink: o-
wired: OO
young: ..
```

`-r` chooses a random character with random eyes, bubble and tongue. The options that are set are kept, e.g. `-r -e borg` always uses the same eyes.

```sh
fortune | asciistuff cowsay -r
```

### Lists

- `-l` draws every available character with its name.
- `-L` draws them with every variation of eyes, bubble and tongue.
- `-E` lists the eyes.

These lists and the random choice leave out what is not safe for work, unless `-x` is set.

### Coming from `cowpy`

ASCIIstuff used to depend on [`cowpy`](https://github.com/jeffbuttars/cowpy), which installs a command with the same name. This is not the case anymore, but the subcommand supports the same options, except `--copy`. An alias can therefore replace it:

```sh
alias cowpy="asciistuff cowsay"
```
