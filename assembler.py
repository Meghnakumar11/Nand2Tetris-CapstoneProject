#!/usr/bin/env python3
"""Hack assembler (.asm -> .hack)      K = 14

Usage:  python assembler.py Prog.asm        (writes Prog.hack next to it)

Pass 1: strip comments/blank lines, record label -> ROM address.
Pass 2: translate every line to 16 bits; new variables get RAM 16, 17, 18 ...

Extra feature (K = 14, K mod 3 = 2):
    Print a WARNING if the same label is written twice.
"""
import sys

COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101", "!A": "0110001",
    "-D": "0001111", "-A": "0110011", "D+1": "0011111", "A+1": "0110111",
    "D-1": "0001110", "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
}
DEST = {"": "000", "M": "001", "D": "010", "MD": "011",
        "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}

SYMBOLS = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
           "SCREEN": 16384, "KBD": 24576}
SYMBOLS.update({"R%d" % i: i for i in range(16)})


def clean(line):
    """Remove comment and all whitespace."""
    return "".join(line.split("//")[0].split())


def first_pass(lines):
    """Return (symbol table, list of (line_no, instruction)). Warn on duplicate labels."""
    symbols = dict(SYMBOLS)
    label_line = {}              # label -> source line where first defined
    instrs = []
    for n, raw in enumerate(lines, 1):
        line = clean(raw)
        if not line:
            continue
        if line.startswith("(") and line.endswith(")"):
            name = line[1:-1]
            if name in label_line:                       # <-- K=14 extra feature
                print("Warning: Line %d: label '%s' is already defined on line %d"
                      % (n, name, label_line[name]), file=sys.stderr)
                continue                                  # keep the first definition
            label_line[name] = n
            symbols[name] = len(instrs)
        else:
            instrs.append((n, line))
    return symbols, instrs


def translate_c(line):
    dest, comp, jump = "", line, ""
    if "=" in comp:
        dest, comp = comp.split("=", 1)
    if ";" in comp:
        comp, jump = comp.split(";", 1)
    if comp not in COMP and comp.count("+") == 1:        # allow M+D for D+M
        a, b = comp.split("+")
        comp = b + "+" + a
    if comp not in COMP:
        raise ValueError("invalid instruction")
    if dest not in DEST:
        dest = "".join(sorted(dest, key="AMD".index)) if set(dest) <= set("AMD") else dest
    if dest not in DEST:
        raise ValueError("invalid destination '%s'" % dest)
    if jump not in JUMP:
        raise ValueError("invalid jump '%s'" % jump)
    return "111" + COMP[comp] + DEST[dest] + JUMP[jump]


def assemble(lines):
    symbols, instrs = first_pass(lines)
    next_var = 16
    out, errors = [], 0
    for n, line in instrs:
        try:
            if line.startswith("@"):
                val = line[1:]
                if not val:
                    raise ValueError("invalid instruction")
                if val.isdigit():
                    addr = int(val)
                else:
                    if val not in symbols:
                        symbols[val] = next_var
                        next_var += 1
                    addr = symbols[val]
                if addr > 32767:
                    raise ValueError("address out of range")
                out.append(format(addr, "016b"))
            else:
                out.append(translate_c(line))
        except (ValueError, KeyError) as e:
            print("Line %d: %s (%s)" % (n, e, line), file=sys.stderr)
            errors += 1
    return out, errors


def main():
    if len(sys.argv) != 2:
        print("Usage: python assembler.py Prog.asm")
        sys.exit(1)
    path = sys.argv[1]
    with open(path) as f:
        out, errors = assemble(f.readlines())
    if errors:
        print("%d error(s); no .hack file written." % errors, file=sys.stderr)
        sys.exit(1)
    with open(path.rsplit(".", 1)[0] + ".hack", "w") as f:
        f.write("\n".join(out) + "\n")
    print("Wrote %d instructions." % len(out))


if __name__ == "__main__":
    main()
