import re


def read_txt(path: str) -> str:
    print("[INFO] read_txt() is executed.")
    try:
        with open(path, "r") as file:
            return file.read()
    except FileNotFoundError:
        print("[ERROR] file not found!")
    
        
def extract_dates(text: str) -> list[str]:
    print("[INFO] extract_dates() is executed.")
    
    pattern = r"\d{4}/\d{2}/\d{2}|[A-Z][a-z]+ \d{1,2}, \d{4}"

    return re.findall(pattern, text)


def main():
    text = read_txt("input/input.txt")
    print(extract_dates(text))


if __name__ == "__main__":
    main()