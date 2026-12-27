import os

ENTRY = (
    '"Hallelujah" — 214 plays; I replay the broken "hallelujah" '
    "because it's the only prayer my divorce lawyer never billed me for."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
