import pandas as pd
df=pd.read_parquet('Deutschland/Common_stock_list_Germany.parquet')
df1=df[df['Instrument Status']=='Active']
ticker_list=df1['Mnemonic'].to_list()
