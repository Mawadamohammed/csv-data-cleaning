"""Creates a small, fake, deliberately messy sales file (data/messy_sales.csv).
All names and numbers are invented. Run once: python make_sample_data.py"""
import csv

rows = [
    ["order_id", "customer_name", "city", "order_date", "product", "quantity", "price"],
    ["1001", "  ahmed ali ", "cairo", "2026-01-05", "Laptop Bag", "2", "350"],
    ["1002", "SARA HASSAN", "Giza", "05/01/2026", "Mouse", "1", "120.5"],
    ["1003", "Omar Khaled", "alexandria", "2026/01/07", "Keyboard", "3", "EGP 480"],
    ["1004", "Mona Samir", "Cairo ", "08-01-2026", "Monitor", "1", "2,950"],
    ["1005", "Youssef Adel", "Giza", "2026-01-09", "Mouse", "", "120.5"],
    ["1002", "SARA HASSAN", "Giza", "05/01/2026", "Mouse", "1", "120.5"],
    ["1006", "Nour Tarek", "Cairo", "2026-01-10", "Laptop Bag", "-1", "350"],
    ["1007", "ahmed ali", "Cairo", "not available", "Keyboard", "1", "480"],
    ["1008", "Layla Mostafa", "ALEXANDRIA", "2026-01-12", "Monitor", "2", "2950"],
    ["1009", "", "Giza", "2026-01-13", "Mouse", "4", "120.5"],
    ["1010", "Hana Ibrahim", "Cairo", "13/01/2026", "Keyboard", "2", "480"],
    ["1011", "Karim Nabil", "cairo", "2026-01-15", "Laptop Bag", "1", ""],
    ["1012", "Salma Fathy", "Giza", "2026-01-16", "Monitor", "1", "2950"],
]
with open("data/messy_sales.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)
print("created data/messy_sales.csv with", len(rows) - 1, "rows")
