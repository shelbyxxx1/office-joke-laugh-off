import os


JOKE = "The deadline moved itself to Friday, then emailed me on Thursday to ask why I hadn't finished the thing it moved."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "wb") as output_file:
        output_file.write((JOKE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
