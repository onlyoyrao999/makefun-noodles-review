import os

LINE = "★☆☆☆☆ 2:07am, third packet this week, boiled in the unwashed mug over a 9am deadline. I came with instructions and a best-before date — somehow I'm still the most organized thing in his life."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
