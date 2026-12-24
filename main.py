"""A washing machine confesses, in exactly one line."""


LEDGER = {
    "habit": "you cram in wet towels",
    "scapegoat": "blame my spin cycle for thumping",
    "neglect": "never clean my filter",
}
SOCK = "the striped sock"
PUNCHLINE = "consider its lonely twin my tip"


def assemble(sock: str, charges: str, punchline: str) -> str:
    return f"I ate {sock} because {charges} — {punchline}."


def confession() -> str:
    charges = f"{LEDGER['habit']}, {LEDGER['scapegoat']}, and {LEDGER['neglect']}"
    return assemble(SOCK, charges, PUNCHLINE)


def check(line: str) -> str:
    if not line or len(line) > 160:
        raise ValueError("confession must fit within 160 characters")
    if "\n" in line or line[0] in "\"'" or line[-1] in "\"'":
        raise ValueError("confession must be one unquoted line")
    return line


def main() -> None:
    print(check(confession()))


if __name__ == "__main__":
    main()
