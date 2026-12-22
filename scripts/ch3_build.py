import pandas as pd, numpy as np, sys
G='/mnt/project-files/github/'
old=pd.read_csv('/mnt/project-files/linkedin-perfil/serie-kilos-y-pesos/datos/ipc2010_carne.csv',dtype={'Cod':str},parse_dates=['Fecha']); old=old[old.Cod=='01121'].set_index('Fecha').Indice
det=pd.read_csv(G+'inflacion-alimentos-uruguay/datos/ipc_detalle_2022.csv',dtype={'CodItem':str},parse_dates=['Fecha'])
it=pd.read_csv(G+'inflacion-alimentos-uruguay/datos/dim_item_ipc.csv',dtype={'CodItem':str})
vac=it[it.CodItem.str.match(r'^011221(0[1-9]|1[0-3])$')]
d=det[det.CodItem.isin(vac.CodItem)].merge(vac[['CodItem','Ponderacion']])
new=d.groupby('Fecha').apply(lambda g:(g.Indice*g.Ponderacion).sum()/g.Ponderacion.sum(),include_groups=False)
k=old.loc['2022-10-01']/new.loc['2022-10-01']
ipc=pd.concat([old[old.index<'2022-10-01'], new*k]).sort_index(); ipc.name='IPCCarneVacuna'
gen=pd.read_csv(G+'inflacion-alimentos-uruguay/datos/ipc_divisiones_2010.csv',dtype={'CodDivision':str},parse_dates=['Fecha'])
gen=gen[gen.CodDivision=='00'].set_index('Fecha').Indice.rename('IPCGeneral')
m=pd.read_csv(G+'exportaciones-carne-uruguay/datos/exp_carne_mensual.csv',parse_dates=['Fecha']); b=m[m.Especie=='Bovina'].set_index('Fecha')
px=(b.MilesUSD*1000/b.TonPesoCanal).rename('PrecioExpUSD')
c=pd.read_excel(sys.argv[1],header=0); c['Fecha']=pd.to_datetime(c.Fecha,format='%d-%m-%Y')
for col in ['Dólar.USA.Compra','Dólar.USA.Venta']: c[col]=pd.to_numeric(c[col],errors='coerce')
c['mid']=(c['Dólar.USA.Compra']+c['Dólar.USA.Venta'])/2
usd=c.set_index('Fecha').mid.resample('MS').mean().rename('Dolar')
df=pd.concat([ipc,gen,px,usd],axis=1).loc['2010-12-01':'2026-11-01']; df['PrecioExpUYU']=df.PrecioExpUSD*df.Dolar
df.index.name='Fecha'; df.to_csv('/mnt/project-files/linkedin-perfil/serie-kilos-y-pesos/datos/ch3_series.csv',float_format='%.4f')
