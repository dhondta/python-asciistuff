# -*- coding: UTF-8 -*-
from collections import OrderedDict

from .__common__ import *
from .lolcat import *


__all__ = ["AsciiFile"]


DEFAULT_PARAMS = {'adjust': "center"}
PARAM_VALUES = {
    'adjust':  ["left", "center", "right"],
    'bgcolor': ["random"] + list(BGCOLORS),
    'fgcolor': ["lolcat", "random"] + list(FGCOLORS),
}
SECTION_NAME = r"[A-Za-z0-9_\-]+"
SECTION_LINE = re.compile(r"^\.section\:\s(?P<section>" + SECTION_NAME + r")(?:\[(?P<params>([a-z]+\=[a-z_]+)"
                          r"(\,[a-z]+\=[a-z_]+)*)\])?\s*$")

ESCAPE_CODE = re.compile(r"((?:\x9B|\x1B\[)[0-?]*[ -\/]*[@-~])")
RESET = "\x1b[0m"


def _adjust(line, width, mode):
    """ Pad the line to the given width, not counting escape codes. """
    n = max(0, width - len(strip_escape_codes(line)))
    left = {'left': 0, 'center': n // 2 + (n & width & 1), 'right': n}[mode]  # same rounding as str.center
    return " " * left + line + " " * (n - left)


def _randomize(text, colors, reset):
    """ Set a random color for each character, leaving the escape codes unchanged. """
    s = ""
    for i, token in enumerate(ESCAPE_CODE.split(text)):
        if i % 2 == 1:  # escape code
            s += token
            continue
        for c in token:
            s += c + reset if c == "\n" else (reset if c in " '\"" else choice(colors)) + c
    return s


class AsciiFile(object):
    """ ASCII art custom file format (with sections).
    
    This organizes ASCII art contents as sections in a custom file format for applying different style parameters.
    
    :param path: path to the ASCII art file
    """
    def __init__(self, path=None):
        self.__sections = OrderedDict()
        self.__params = {}
        self.path = None
        self.load(path)
    
    def __add__(self, section):
        if isinstance(section, (list, tuple)):
            section = "\n".join(map(str, section))
        elif isinstance(section, dict):
            section = "\n".join(".section: {}\n{}".format(k, v) for k, v in section.items())
        else:
            section = str(section)
        self._parse(section)
        return self

    def __delitem__(self, section):
        del self.__sections[section]
        del self.__params[section]
    
    def __getitem__(self, section):
        return self.__sections[section], self.__params[section]
    
    def __repr__(self):
        s = ""
        for section, text in self.__sections.items():
            p = ",".join("{}={}".format(*kv) for kv in self.__params[section].items())
            p = ["", "[{}]".format(p)][len(p) > 0]
            s += ".section: {}{}\n".format(section, p)
            s += str(text) + "\n"
        return s
    
    def __setitem__(self, section, content):
        params = {k: v for k, v in DEFAULT_PARAMS.items()}
        if isinstance(section, (list, tuple)):
            section, _ = section
            AsciiFile.check_params(_)
            params.update(_)
        self.__sections[section] = content
        self.__params[section] = params
    
    def __str__(self):
        t, color_changed = "", False
        for section, content, params in self.items():
            text = str(content)
            adjust, bgcolor, fgcolor = map(params.get, ["adjust", "bgcolor", "fgcolor"])
            # apply parameters in the following order: adjust, fgcolor, bgcolor (lolcat needs a text with no color)
            if adjust is not None:
                w = get_terminal_size().columns
                text = "\n".join(_adjust(l, w, adjust) for l in text.split("\n"))
            # ensure that the next section starts on a new line
            if adjust is not None or not text.endswith("\n"):
                text += "\n"
            if "random" in [bgcolor, fgcolor]:
                text = strip_escape_codes(text)
            for value, colors in [(fgcolor, FGCOLORS), (bgcolor, BGCOLORS)]:
                if value is None:
                    continue
                if value == "lolcat":
                    # Lolcat ends each line, including the last one, with a line break
                    text = str(Lolcat(text[:-1])) if text != "\n" else text
                else:
                    if value == "random":
                        text = _randomize(text, list(colors.values()), colors['reset'])
                    else:
                        # set the color again after each reset code from the content (e.g. from a quote)
                        code = colors[value]
                        text = code + text.replace(RESET, RESET + code)
                    Lolcat.ctr = (Lolcat.ctr + text.count("\n")) % 256
                color_changed = True
            # then add the text to the final string
            t += text
            if color_changed:
                t += BGCOLORS['reset'] + FGCOLORS['reset']
        return t + " "
    
    def __sub__(self, section):
        if section in self.__sections:
            del self.__sections[section]
        if section in self.__params:
            del self.__params[section]
        return self
    
    def _parse(self, text):
        # collect the sections first, so that nothing is changed if the format is bad
        main = lines = []
        sections = []
        for l in text.split("\n"):
            if l.startswith(".section: "):
                m = SECTION_LINE.search(l)
                if m is None:
                    raise ValueError("Bad section line format")
                params = dict(pair.split("=") for pair in (m.group("params") or "").split(",") if pair != "")
                AsciiFile.check_params(params)
                lines = []
                sections.append((m.group("section"), params, lines))
            else:
                lines.append(l)
        # text without a section header goes to section "main", after its current content if any
        main = "\n".join(main)
        if main != "":
            if "main" in self.__sections:
                current = str(self.__sections["main"])
                main = current + ("" if current.endswith("\n") else "\n") + main
            self.__sections["main"] = main
            self.__params.setdefault("main", {})
        for section, params, lines in sections:
            self.__sections[section] = "\n".join(lines)
            self.__params[section] = params
    
    def get(self, section, default=None):
        try:
            return self[section]
        except KeyError:
            return default
    
    def items(self):
        for section, content in self.__sections.items():
            yield section, content, self.__params[section]
    
    def load(self, path=None):
        path = path or self.path
        if path is not None:
            with open(path, encoding="utf-8") as f:
                text = f.read()
            # the last line break ends the last section's last line, it does not belong to its content
            self.text = text[:-1] if text.endswith("\n") else text
            self.path = str(path)
    
    def param(self, section, param, value):
        if section not in self.sections:
            raise KeyError("Section '{}' does not exist".format(section))
        AsciiFile.check_params({param: value})
        self.__params[section][param] = value
    
    def save(self, path=None):
        path = path or self.path
        if path is None:
            raise ValueError("No path to save to")
        for section in self.sections:
            if re.fullmatch(SECTION_NAME, str(section)) is None:
                raise ValueError("Bad section name '{}' ; should only contain [A-Za-z0-9_-]".format(section))
        path = str(path)
        if not path.endswith(".asc"):
            path += ".asc"
        with open(path, 'w', encoding="utf-8") as f:
            f.write(repr(self))
        self.path = path
    
    @property
    def sections(self):
        return self.__sections.keys()
    
    @property
    def text(self):
        return str(self)
    
    @text.setter
    def text(self, text):
        self.__sections = OrderedDict()
        self.__params = {}
        self._parse(text)
    
    @staticmethod
    def check_params(params):
        if not isinstance(params, dict):
            raise ValueError("'{}' shall be a dictionary".format(params))
        for k, v in params.items():
            try:
                choices = PARAM_VALUES[k]
            except KeyError:
                raise ValueError("Bad parameter name [{}]".format("|".join(PARAM_VALUES.keys())))
            if v not in choices:
                raise ValueError("Bad parameter value [{}]".format("|".join(choices)))

