import os

ENTRY = "Sorry, boss — Mrs. Chen mistook me for her son in the lift; I now drive her to bingo Sundays."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
