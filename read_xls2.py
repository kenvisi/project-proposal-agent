import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

file_path = r'C:\Users\S1113687\Desktop\project-proposal-agent\temp_score.xls'
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 400)
pd.set_option('display.max_colwidth', 80)

for sheet in ['积分获取政策', '奖品兑换方案', 'UK门店V2C达标测算', '返利比例验证']:
    df = pd.read_excel(file_path, sheet_name=sheet, header=None)
    print(f'\n=== Sheet: {sheet} ===')
    print(f'Shape: {df.shape}')
    print(df.to_string())
    print('\n' + '='*100)
