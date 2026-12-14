import os

# The excuse a boss might actually accept: the estimate, by day.
ENTRY = (
    "Honestly? I estimated two days, spent day one confidently wrong, "
    "day two quietly right, and today I'm writing this excuse instead of "
    "the last 10% — which was never going to take an hour."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
