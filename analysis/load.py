import pandas as pd
U='/mnt/user-data/uploads/'
FA=U+'e583f27f-asrs_flight-attendant_2019-01_to_2026-12.csv'
A2=U+'0933c2bb-asrs_a220_2019-01_to_2026-12.csv'
def load(p):
    d=pd.read_csv(p,header=[0,1],low_memory=False,encoding_errors='replace')
    d.columns=[f"{a}|{b}" for a,b in d.columns]
    return d
