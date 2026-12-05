import os
# A century-late ticket, delivered right on apocalypse schedule.

LINE = "October 4, 2057: Earth ends when Sputnik's 100-year-old parking ticket finally arrives, stamped 'tow immediately.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
