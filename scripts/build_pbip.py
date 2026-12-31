"""Genera el tablero «Del puerto al súper» (capítulo 3 de la serie Kilos y pesos).
Uso: python build_pbip.py <carpeta_salida_pbip> <tema.json> ; después: python aplicar_marca.py ...
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pbip_lib import *
p = Proyecto(sys.argv[1], 'TableroPuertoSuper', 'C:\\TableroPuertoSuper\\datos\\')
p.calendario(2010, 2026)
p.csv_table('Series', 'series_mensual.csv', [('Fecha', DATE), ('IPCCarneVacuna', NUM), ('IPCGeneral', NUM), ('PrecioExpUSD', NUM), ('Dolar', NUM), ('PrecioExpUYU', NUM)],
            hidden_cols=('Fecha',), fmts={'IPCCarneVacuna': '0.00', 'IPCGeneral': '0.00', 'PrecioExpUSD': '#,0', 'Dolar': '0.00', 'PrecioExpUYU': '#,0'})
p.csv_table('PruebaAzar', 'prueba_azar.csv', [('Desplazamiento', INT), ('Correlacion', NUM)], fmts={'Correlacion': '0.00'})
p.csv_table('Rezagos', 'rezagos.csv', [('Meses', INT), ('CorrPesos', NUM), ('CorrDolares', NUM)], fmts={'CorrPesos': '0.00', 'CorrDolares': '0.00'})
p.rel('Series', 'Fecha', 'Calendario', 'Date')
def interanual(col):
    return f'''VAR Act = SUM ( Series[{col}] )
VAR Ant = CALCULATE ( SUM ( Series[{col}] ), DATEADD ( Calendario[Date], -12, MONTH ) )
RETURN
    IF ( NOT ISBLANK ( Act ) && NOT ISBLANK ( Ant ), DIVIDE ( Act, Ant ) - 1 )'''
def anual(col):
    return f'''VAR A = MAX ( Calendario[Año] )
VAR Act = CALCULATE ( AVERAGE ( Series[{col}] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A )
VAR Ant = CALCULATE ( AVERAGE ( Series[{col}] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A - 1 )
VAR MesesAct = CALCULATE ( COUNT ( Series[{col}] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A )
VAR MesesAnt = CALCULATE ( COUNT ( Series[{col}] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A - 1 )
RETURN
    IF ( MesesAct = 12 && MesesAnt = 12, DIVIDE ( Act, Ant ) - 1 )'''
P1 = '+0.0%;-0.0%;0.0%'
p.m('Carne vacuna en el súper %', 'Mes a mes', P1, interanual('IPCCarneVacuna'), 'IPC de la carne vacuna fresca, contra el mismo mes del año anterior.')
p.m('Inflación general %', 'Mes a mes', P1, interanual('IPCGeneral'))
p.m('Exportación en dólares %', 'Mes a mes', P1, interanual('PrecioExpUSD'), 'Precio de exportación de la carne bovina (USD por tonelada peso canal).')
p.m('Dólar %', 'Mes a mes', P1, interanual('Dolar'), 'Promedio mensual del dólar (BROU, punto medio entre compra y venta).')
p.m('Exportación en pesos %', 'Mes a mes', P1, interanual('PrecioExpUYU'), 'Precio de exportación convertido a pesos con el dólar del mes.')
p.m('Exportación en pesos, mes anterior %', 'Mes a mes', P1, "CALCULATE ( [Exportación en pesos %], DATEADD ( Calendario[Date], -1, MONTH ) )", 'La variación del precio de exportación del mes anterior: es la que más se parece a la del súper.')
p.m('Dólar promedio', 'Mes a mes', '0.00', 'AVERAGE ( Series[Dolar] )')
p.m('Súper, año %', 'Año a año', P1, anual('IPCCarneVacuna'), 'Variación del promedio anual contra el promedio del año anterior. Solo entre años con los 12 meses.')
p.m('Exportación en pesos, año %', 'Año a año', P1, anual('PrecioExpUYU'))
p.m('Exportación en dólares, año %', 'Año a año', P1, anual('PrecioExpUSD'))
p.m('Inflación general, año %', 'Año a año', P1, anual('IPCGeneral'))
p.m('Relación real', 'Prueba del azar', '0.00', 'CALCULATE ( MAX ( Rezagos[CorrPesos] ), Rezagos[Meses] = 1 )', 'Correlación entre las variaciones del súper y del precio de exportación en pesos del mes anterior (2012-2025).')
p.m('Relación en pesos', 'Prueba del azar', '0.00', 'MAX ( Rezagos[CorrPesos] )')
p.m('Relación en dólares', 'Prueba del azar', '0.00', 'MAX ( Rezagos[CorrDolares] )')
p.m('Relación al azar', 'Prueba del azar', '0.00', 'MAX ( PruebaAzar[Correlacion] )', 'Correlación con la serie de exportación corrida en el tiempo: lo que daría el azar.')
p.m('Máximo del azar', 'Prueba del azar', '0.000', 'CALCULATE ( MAX ( PruebaAzar[Correlacion] ), REMOVEFILTERS ( PruebaAzar ) )')
p.m('Veces que el azar alcanzó la relación real', 'Prueba del azar', '0', 'VAR Real = [Relación real]\nRETURN\n    CALCULATE ( COUNTROWS ( PruebaAzar ), PruebaAzar[Correlacion] >= Real ) + 0')
p.m('Pruebas al azar', 'Prueba del azar', '0', 'CALCULATE ( COUNTROWS ( PruebaAzar ), REMOVEFILTERS ( PruebaAzar ) )')
p.m('Fuentes (texto)', 'Textos', '', '"INE, BROU e INAC · 2010 a 2026"')
p.modelo()

FM, FC = p.FM, p.FC
p.page('p1', '1 · Se mueven juntas'); p.page('p2', '2 · La prueba del azar'); p.page('p3', '3 · Pesos y dólares'); p.page('p4', '4 · Año por año')
# 1
p.titulo('p1', 'Se mueven juntas, con un mes de diferencia'); p.subtitulo('p1', 'Fuentes (texto)')
for i, (k, m_, t) in enumerate([('k1', 'Relación real', 'Relación súper y exportación (0 a 1)'), ('k2', 'Máximo del azar', 'Lo máximo que dio el azar'), ('k3', 'Veces que el azar alcanzó la relación real', 'Veces que el azar la alcanzó')]):
    p.card('p1', k, 24 + i * 310, 88, 294, 120, m_, t, z=i + 1)
p.vis('p1', 'linea', 'lineChart', 24, 224, 920, 480, roles={"Category": [(FC('Calendario', 'InicioMes'), 'Mes')], "Y": [FM('Carne vacuna en el súper %'), FM('Exportación en pesos, mes anterior %')]},
      title='Variación contra el mismo mes del año anterior: carne vacuna en el súper y precio de exportación en pesos del mes anterior', z=10)
p.insight('p1', 960, 88, 296, 616, 'Lo que muestran los datos', [
    'Cuando el precio de exportación de la carne bovina sube en pesos, la carne vacuna en el súper sube al mes siguiente. Cuando baja, también baja.',
    'Entre 2012 y 2025 la relación entre las dos variaciones es de 0,83 en una escala de 0 a 1.',
    'Que se muevan juntas no prueba que una cause la otra: puede haber algo detrás de las dos.'])
# 2
p.titulo('p2', 'El azar no llega ni a la mitad'); p.subtitulo('p2', 'Fuentes (texto)')
p.card('p2', 'k1', 24, 88, 294, 120, 'Relación real', 'Relación real', z=1); p.card('p2', 'k2', 334, 88, 294, 120, 'Máximo del azar', 'Máximo al azar', z=2); p.card('p2', 'k3', 644, 88, 300, 120, 'Pruebas al azar', 'Pruebas al azar', z=3)
p.vis('p2', 'azar', 'clusteredColumnChart', 24, 224, 920, 480, roles={"Category": [(FC('PruebaAzar', 'Desplazamiento'), 'Meses de corrimiento')], "Y": [FM('Relación al azar')]},
      title='Relación con la serie de exportación corrida N meses (lo que daría el azar)', sort=(FC('PruebaAzar', 'Desplazamiento'), 'Ascending'), z=10)
p.insight('p2', 960, 88, 296, 616, 'Cómo se hizo la prueba', [
    'Corrí la serie de exportación contra la del súper de a un mes, desde 24 meses en adelante, para que coincidan meses que no tienen nada que ver.',
    'Cada barra es la relación que aparece así, por casualidad. La más alta llega a 0,325. La real es 0,83.',
    'Antes de llamar patrón a algo, conviene saber cuánto daría el azar.'])
# 3
p.titulo('p3', 'En pesos se parecen más que en dólares'); p.subtitulo('p3', 'Fuentes (texto)')
p.vis('p3', 'rezagos', 'clusteredColumnChart', 24, 88, 620, 616, roles={"Category": [(FC('Rezagos', 'Meses'), 'Meses de diferencia')], "Y": [FM('Relación en pesos'), FM('Relación en dólares')]},
      title='Relación con el súper según los meses de diferencia', sort=(FC('Rezagos', 'Meses'), 'Ascending'), z=1)
p.vis('p3', 'dolar', 'lineChart', 660, 88, 596, 360, roles={"Category": [(FC('Calendario', 'InicioMes'), 'Mes')], "Y": [FM('Dólar promedio')]}, title='Dólar promedio mensual (pesos por dólar)', z=2)
p.insight('p3', 660, 464, 596, 240, 'Lo que muestran los datos', [
    'Lo que llega al súper es el precio de afuera convertido a pesos. Con un mes de diferencia, la relación es 0,63 en dólares y 0,83 en pesos.',
    'La relación más fuerte aparece con un mes de diferencia y se va apagando después del cuarto mes.'])
# 4
p.titulo('p4', 'Acá se mueve, pero menos que afuera'); p.subtitulo('p4', 'Fuentes (texto)')
p.vis('p4', 'anios', 'clusteredColumnChart', 24, 88, 920, 616, roles={"Category": [FC('Calendario', 'Año')], "Y": [FM('Exportación en pesos, año %'), FM('Súper, año %'), FM('Inflación general, año %')]},
      title='Variación de los promedios anuales (años completos, 2012 a 2025)', sort=(FC('Calendario', 'Año'), 'Ascending'), z=1,
      objects={"dataPoint": [{"properties": {"fill": {"solid": {"color": p.L(f"'{c}'")}}}, "selector": {"metadata": f"Medidas.{k}"}}   # mismos colores que la página 1
                             for k, c in (('Exportación en pesos, año %', '#C7AB6E'), ('Súper, año %', '#0F3828'), ('Inflación general, año %', '#757566'))]})
p.insight('p4', 960, 88, 296, 616, 'Lo que muestran los datos', [
    'En 2023 el precio de exportación en pesos cayó 19,9% y la carne vacuna en el súper bajó 2,5%.',
    'En 2025 la exportación en pesos subió 21,1% y el súper 11,5%, contra 4,6% de la inflación general.',
    'El súper acompaña la dirección, pero se mueve bastante menos.'])
p.informe(sys.argv[2])
doc_medidas(p, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'modelo-y-medidas.md'), 'Modelo y medidas · Del puerto al súper',
            'Cuatro tablas con datos y una tabla de calendario. Los CSV están en `datos/` y se cargan desde el parámetro `CarpetaDatos`.',
            [('Calendario', 'Tabla de fechas en DAX, de 2010 a 2026'), ('Series', 'Una fila por mes: IPC carne vacuna, IPC general, precio de exportación en USD, dólar y precio en pesos'),
             ('PruebaAzar', 'Relación con la serie de exportación corrida de 24 a 144 meses'), ('Rezagos', 'Relación con 0 a 6 meses de diferencia, en pesos y en dólares')])
