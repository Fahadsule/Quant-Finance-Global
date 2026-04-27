import pandas as pd

df = pd.read_csv('xetra.csv', delimiter=';', skiprows=2)

df = df[[
    'Product Status',
    'Instrument Status',
    'Instrument',
    'Mnemonic',
    'ISIN',
    'Instrument Type',
    'Issue Date',
    'Maturity Date',
    'Coupon Rate'
]]

types = {
    "CS": "Common_stock_list_Germany.parquet",
    "BOND": "bonds_list_Germany.parquet",
    "ETF": "ETF_list_Germany.parquet",
    "ETC": "ETC_list_Germany.parquet",
    "ETN": "ETN_list_Germany.parquet",
    "FUN": "Funds_list_Germany.parquet",
    "WAR": "Warrants_list_Germany.parquet",
    "OTHER": "Others_Germany.parquet"
}

for t, file in types.items():
    subset = df[df['Instrument Type'] == t]
    subset.to_parquet(f'Deutschland/{file}')
    print(f"{t} loaded -----------------------------------------------------🏆")