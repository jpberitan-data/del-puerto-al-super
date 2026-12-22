"""Calcula la relación entre el precio de la carne vacuna en el súper y el precio de exportación, y la prueba del azar.
Uso: python prueba_azar.py ../datos/series_mensual.csv ../datos
Escribe rezagos.csv (relación con 0 a 6 meses de diferencia) y prueba_azar.csv (relación con la serie corrida en el tiempo).
"""
import sys, numpy as np, pandas as pd
s = pd.read_csv(sys.argv[1], parse_dates=['Fecha'], index_col='Fecha')
y = s.pct_change(12, fill_method=None) * 100          # variación contra el mismo mes del año anterior
rez = pd.DataFrame({'Meses': range(7),
                    'CorrPesos': [round(y.IPCCarneVacuna.corr(y.PrecioExpUYU.shift(l)), 2) for l in range(7)],
                    'CorrDolares': [round(y.IPCCarneVacuna.corr(y.PrecioExpUSD.shift(l)), 2) for l in range(7)]})
rez.to_csv(f'{sys.argv[2]}/rezagos.csv', index=False)
ok = pd.concat([y.IPCCarneVacuna, y.PrecioExpUYU.shift(1)], axis=1).dropna()
a, b = ok.iloc[:, 0].values, ok.iloc[:, 1].values
real = np.corrcoef(a, b)[0, 1]
# Prueba del azar: se corre una serie contra la otra (de 24 meses en adelante, para que no coincidan meses cercanos)
null = [abs(np.corrcoef(a, np.roll(b, k))[0, 1]) for k in range(24, len(a) - 24)]
pd.DataFrame({'Desplazamiento': range(24, 24 + len(null)), 'Correlacion': np.round(null, 4)}).to_csv(f'{sys.argv[2]}/prueba_azar.csv', index=False)
print(f'relación real {real:.2f} con {len(a)} meses; azar: máximo {max(null):.2f}, percentil 95 {np.percentile(null, 95):.2f}')
