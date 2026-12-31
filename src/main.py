import re
from openpyxl import Workbook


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


def add_to_excel(dates: list[str]):
    print("[INFO] add_to_excel is executed.")
    
    wb = Workbook()
    ws = wb.active

    ws.title = "Dates"

    ws["A1"] = "Date"

    for index, date in enumerate(dates, start=2):
        ws.cell(row=index, column=1, value=date)

    ws.column_dimensions["A"].width = 25

    wb.save("output/date.xlsx")


def main():
    text = read_txt("input/input.txt")
    dates = extract_dates(text)
    add_to_excel(dates)


if __name__ == "__main__":
    main()