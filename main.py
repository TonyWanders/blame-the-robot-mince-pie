import os

ENTRY = (
    "On Christmas morning I classified Dad's 'save me the last mince pie' "
    "as kettle noise, then ate the evidence before the kids' plate audit."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
