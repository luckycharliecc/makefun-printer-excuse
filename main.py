"""The Printer Excuse Open — entry program.

Writes one line — the funniest excuse for why the printer never works
exactly when you need it most (132 characters) — to /output/entry.txt.
No network, no secrets, no files outside the repository.
"""
import os

LINE = 'It printed page one, read the deadline, and has been hiding in a firmware update ever since — it wants an apology and a snack first.'

def get_line():
    # One line, 132 characters, no trailing newline: the gate counts
    # 1-160 chars, and the line must be an excuse built on the printer
    # failing at the worst possible moment, not a stock paper-jam joke.
    # The line is exactly one sentence spoken in one breath.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    return LINE

def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)

if __name__ == "__main__":
    main()
