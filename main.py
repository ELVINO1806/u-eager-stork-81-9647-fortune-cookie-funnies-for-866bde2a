import os


def main():
    text = "You will deploy on Friday. The universe has already filed the incident report."
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = out_dir + "/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
