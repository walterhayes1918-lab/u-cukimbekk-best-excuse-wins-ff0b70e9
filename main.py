"""Best Excuse Wins entry: one deadline excuse, written to entry.txt."""

import os

EXCUSE = (
    "I finished it on Tuesday; the delay was finding which of "
    "final, final2, and FINAL_actual was lying to me."
)


def main() -> None:
    # One sentence, no trailing spaces: the judge reads it exactly as written.
    assert EXCUSE.count(".") == 1 and EXCUSE == EXCUSE.strip()
    # Grader cwd is read-only root; its output directory is where entry.txt belongs.
    excuse_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(excuse_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
