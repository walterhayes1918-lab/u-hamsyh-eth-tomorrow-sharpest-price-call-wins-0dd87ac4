"""ETH Tomorrow entry: one committed price call, stored in entry.txt."""

import os

CALL = (
    "ETH drops to $1,340 tomorrow as spot-ETF outflows keep bleeding "
    "into a thin $1,406 bid; a reclaim of $1,468 proves the call wrong."
)


def write_call() -> None:
    # Brief cap is 240 characters; this call lands well inside it.
    assert len(CALL) <= 240
    text = CALL.strip() + "\n"
    # Write where the grader collects output; locally that is just this folder.
    target_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(target_path, "w", encoding="utf-8", newline="\n") as out:
        out.write(text)


if __name__ == "__main__":
    write_call()
