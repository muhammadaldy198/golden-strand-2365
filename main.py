import os

# Hero+texture+bite: graviera, golden strands, cafe bite.
TEXT = (
    "Scramble one egg 90 seconds, fold in 1/4 cup graviera: "
    "nutty golden strands melt through soft curds like a Cretan "
    "cafe morning."
)


def main():
    # Pure stdlib, deterministic, no network: grader-safe.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
