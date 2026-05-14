import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

file_path = r'C:\Users\S1113687\Desktop\project-proposal-agent\temp_score.xls'
xls = pd.ExcelFile(file_path)
print('Sheet names:', xls.sheet_names)

for sheet in xls.sheet_names:
    df = pd.read_excel(file_path, sheet_name=sheet, header=None)
    print(f'\n=== Sheet: {sheet} ===')
    print(f'Shape: {df.shape}')
    pd.set_option('display.max_columns', None)
    pd.set_option('display.max_rows', None)
    pd.set_option('display.width', 300)
    pd.set_option('display.max_colwidth', 50)
    print(df.to_string())
