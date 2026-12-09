"""Best Excuse Wins entry: one deadline excuse, written to entry.txt."""

EXCUSE = (
    "I finished it on Tuesday; the delay was finding which of "
    "final, final2, and FINAL_actual was lying to me."
)


def main() -> None:
    # One sentence, no trailing spaces: the judge reads it exactly as written.
    assert EXCUSE.count(".") == 1 and EXCUSE == EXCUSE.strip()
    with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
