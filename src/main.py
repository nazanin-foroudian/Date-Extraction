def read_txt(path: str) -> str:
    print("[INFO] read_txt() is executed.")
    with open(path, "r") as file:
        return file.read()
    
        

def main():
    text = read_txt("../input/input.txt")
    print(text)


if __name__ == "__main__":
    main()