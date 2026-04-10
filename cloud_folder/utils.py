"""
Cloud Console - Shared utility functions for display and validation.
"""


def print_header(title):
    line = "=" * 50
    print(f"\n{line}\n  {title}\n{line}")


def print_table(headers, rows):
    col_widths = [max(len(str(h)), 10) for h in headers]
    for row in rows:
        for j, cell in enumerate(row):
            if j < len(col_widths):
                col_widths[j] = max(col_widths[j], len(str(cell)))
    fmt = "  ".join(f"{{:<{w}}}" for w in col_widths[:len(headers)])
    print(fmt.format(*headers))
    print("-" * sum(col_widths) + "-" * (2 * (len(headers) - 1)))
    for row in rows:
        padded = list(row) + [""] * (len(headers) - len(row))
        print(fmt.format(*padded[:len(headers)]))


def read_choice(prompt, valid_options):
    while True:
        val = input(prompt).strip().upper()
        if val in [str(o).upper() for o in valid_options]:
            return val
        print("Invalid option. Try again.")


def read_positive_int(prompt, default=None):
    while True:
        val = input(prompt).strip()
        if default is not None and val == "":
            return default
        if val.isdigit() and int(val) > 0:
            return int(val)
        print("Please enter a positive number.")


def read_non_empty(prompt):
    while True:
        val = input(prompt).strip()
        if val:
            return val
        print("This field cannot be empty.")


def is_valid_email(s):
    s = s.strip()
    if "@" not in s or "." not in s:
        return False
    return s.index("@") > 0 and s.rindex(".") > s.index("@")
