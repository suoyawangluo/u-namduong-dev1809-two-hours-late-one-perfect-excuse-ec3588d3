import os

ENTRY = "Sorry boss — I woke two hours late with my cat asleep on my face; apparently my snooze button has whiskers and no mercy. Sprinting in.\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
