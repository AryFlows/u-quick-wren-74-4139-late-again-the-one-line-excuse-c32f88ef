import os

# One sentence, under 140 chars: a landlord-cat, a debt, and a settlement.
EXCUSE = "Sorry I'm late — my cat sat on my shoes like they owed him rent, and leaving took a negotiation settled in treats."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
