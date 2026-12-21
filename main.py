"""Write the one-sentence Wi-Fi backup plan entry."""

import os

ENTRY = "When the Wi-Fi dies completely, my backup plan is to become a medieval messenger, sprinting sticky notes to my neighbors while shouting 'buffering!' until someone feeds me their hotspot password."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
