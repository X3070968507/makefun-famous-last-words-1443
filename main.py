import os

# One line, 121 of 140 characters: green CI, then the dropped table.
ENTRY = (
    "Trust me, I deleted the failing test, so prod is green now. "
    "Wait, why is the database asking who dropped the users table?"
)


def main():
    # The harness reads the line back from /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
