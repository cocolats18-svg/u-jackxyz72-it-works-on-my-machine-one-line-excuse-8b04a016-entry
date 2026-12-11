import os

# Draft: the excuse right after "it works on my machine".
LINE = "— it died at 9:04 a.m. on the CEO's laptop because my machine still has DISABLE_BILLING=true from a demo in 2023."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
