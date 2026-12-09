"""Convert a plain headline to LinkedIn Unicode bold (serif bold, like the example posts).

Usage: python3 tools/bold.py "What does DFT actually calculate?"
"""
import sys


def bold(text):
    out = []
    for ch in text:
        if "A" <= ch <= "Z":
            out.append(chr(0x1D400 + ord(ch) - ord("A")))
        elif "a" <= ch <= "z":
            out.append(chr(0x1D41A + ord(ch) - ord("a")))
        elif "0" <= ch <= "9":
            out.append(chr(0x1D7CE + ord(ch) - ord("0")))
        else:
            out.append(ch)
    return "".join(out)


if __name__ == "__main__":
    print(bold(" ".join(sys.argv[1:])))
