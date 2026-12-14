import os

ENTRY = "You tracked the takeaway driver forty minutes, then needed a code texted to me, the phone you let die, to prove you were you."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
