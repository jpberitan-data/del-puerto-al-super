import pandas as pd, sys, re
MES={'enero':1,'febrero':2,'marzo':3,'abril':4,'mayo':5,'junio':6,'julio':7,'agosto':8,'setiembre':9,'septiembre':9,'octubre':10,'noviembre':11,'diciembre':12}
x=pd.ExcelFile(sys.argv[1]); rows=[]
for s in x.sheet_names:
    df=pd.read_excel(x,s,header=None)
    hdr=None
    for i in range(15):
        if df.iloc[i].astype(str).str.strip().str.fullmatch(r'[A-Za-z]+ \d{4}').any(): hdr=i;break
    sub=df.iloc[hdr+1].astype(str)
    codes=df[0].astype(str).str.strip()
    target=codes.isin(['0112','01121'])
    cur=None
    for j in range(df.shape[1]):
        v=str(df.iat[hdr,j]).strip()
        m=re.match(r'([A-Za-zé]+)\s+(\d{4})',v)
        if m: cur=(int(m.group(2)),MES[m.group(1).lower()])
        if cur and str(sub.iloc[j]).strip().lower().replace('í','i').startswith('indice'):
            for i in df.index[target]:
                rows.append((f'{cur[0]}-{cur[1]:02d}-01',codes[i],float(df.iat[i,j])))
out=pd.DataFrame(rows,columns=['Fecha','Cod','Indice']).drop_duplicates(['Fecha','Cod']).sort_values(['Cod','Fecha'])
out.to_csv(sys.argv[2],index=False); print(out.groupby('Cod').Fecha.agg(['min','max','count']))
