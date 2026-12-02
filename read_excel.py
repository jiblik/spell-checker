import openpyxl
import sys
sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook("C:/Users/User/Desktop/תגובות אורי קראוס - אופטיסטור.xlsx")
ws = wb.active
print(f"Max row: {ws.max_row}, Max col: {ws.max_column}")
for row in ws.iter_rows(min_row=1, values_only=True):
    print(row)
