import sys
from types import ModuleType

import gdb
import pwndbg.color
from pygments.style import Style
from pygments.token import Comment, Keyword, Name, Number, Operator, String, Token


# Only the 8 basic ANSI colors, which kitty's theme maps to the exact Catppuccin values:
# pwndbg rounds hex to 256 colors, and gdb's TUI repaints the terminal's own palette to
# show anything beyond the basic 8.
class Catppuccin_MacchiatoStyle(Style):
    styles = {
        Token: "",
        Comment: "ansigray italic",
        Comment.Preproc: "noitalic ansimagenta",
        Keyword: "ansimagenta",
        Keyword.Type: "ansiyellow",
        Name.Builtin: "ansired",
        Name.Class: "ansiyellow",
        Name.Function: "ansiblue",
        Name.Namespace: "ansiyellow",
        Number: "ansired",
        Operator: "ansicyan",
        String: "ansigreen",
    }


# Pygments looks unknown styles up as pygments.styles.<name>.
module = ModuleType("pygments.styles.catppuccin_macchiato")
module.Catppuccin_MacchiatoStyle = Catppuccin_MacchiatoStyle
sys.modules[module.__name__] = module

# Bright black is beyond the basic 8, so dim the foreground instead.
pwndbg.color.GRAY = "\x1b[2m"

gdb.execute("set syntax-highlight-style catppuccin_macchiato")
gdb.execute("set style tui-border foreground black")
gdb.execute("set style tui-active-border foreground magenta")
