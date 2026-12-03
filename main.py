import os

TEXT = "One star. He bought a standing desk and still sits on my keyboard. I run the meetings now. Feed me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
