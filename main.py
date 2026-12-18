import os

LINE = (
    "At midnight the fridge breathed cold air over my bare feet, "
    "and I ate standing in its doorway like a man paying rent "
    "to a very small, glowing landlord."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
