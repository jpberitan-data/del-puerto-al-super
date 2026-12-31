# Modelo y medidas · Del puerto al súper

Cuatro tablas con datos y una tabla de calendario. Los CSV están en `datos/` y se cargan desde el parámetro `CarpetaDatos`.

## Tablas

| Tabla | Contenido |
|---|---|
| `Calendario` | Tabla de fechas en DAX, de 2010 a 2026 |
| `Series` | Una fila por mes: IPC carne vacuna, IPC general, precio de exportación en USD, dólar y precio en pesos |
| `PruebaAzar` | Relación con la serie de exportación corrida de 24 a 144 meses |
| `Rezagos` | Relación con 0 a 6 meses de diferencia, en pesos y en dólares |

## Relaciones

Todas de varios a uno, con filtro en una dirección.

- `Series[Fecha]` → `Calendario[Date]`

## Medidas (19)

Van en la tabla `Medidas`. Los nombres tienen que ser exactamente estos, porque unas medidas usan otras.

### Mes a mes

**Carne vacuna en el súper %** · formato `+0.0%;-0.0%;0.0%`

IPC de la carne vacuna fresca, contra el mismo mes del año anterior.

```dax
Carne vacuna en el súper % =
VAR Act = SUM ( Series[IPCCarneVacuna] )
VAR Ant = CALCULATE ( SUM ( Series[IPCCarneVacuna] ), DATEADD ( Calendario[Date], -12, MONTH ) )
RETURN
    IF ( NOT ISBLANK ( Act ) && NOT ISBLANK ( Ant ), DIVIDE ( Act, Ant ) - 1 )
```

**Inflación general %** · formato `+0.0%;-0.0%;0.0%`

```dax
Inflación general % =
VAR Act = SUM ( Series[IPCGeneral] )
VAR Ant = CALCULATE ( SUM ( Series[IPCGeneral] ), DATEADD ( Calendario[Date], -12, MONTH ) )
RETURN
    IF ( NOT ISBLANK ( Act ) && NOT ISBLANK ( Ant ), DIVIDE ( Act, Ant ) - 1 )
```

**Exportación en dólares %** · formato `+0.0%;-0.0%;0.0%`

Precio de exportación de la carne bovina (USD por tonelada peso canal).

```dax
Exportación en dólares % =
VAR Act = SUM ( Series[PrecioExpUSD] )
VAR Ant = CALCULATE ( SUM ( Series[PrecioExpUSD] ), DATEADD ( Calendario[Date], -12, MONTH ) )
RETURN
    IF ( NOT ISBLANK ( Act ) && NOT ISBLANK ( Ant ), DIVIDE ( Act, Ant ) - 1 )
```

**Dólar %** · formato `+0.0%;-0.0%;0.0%`

Promedio mensual del dólar (BROU, punto medio entre compra y venta).

```dax
Dólar % =
VAR Act = SUM ( Series[Dolar] )
VAR Ant = CALCULATE ( SUM ( Series[Dolar] ), DATEADD ( Calendario[Date], -12, MONTH ) )
RETURN
    IF ( NOT ISBLANK ( Act ) && NOT ISBLANK ( Ant ), DIVIDE ( Act, Ant ) - 1 )
```

**Exportación en pesos %** · formato `+0.0%;-0.0%;0.0%`

Precio de exportación convertido a pesos con el dólar del mes.

```dax
Exportación en pesos % =
VAR Act = SUM ( Series[PrecioExpUYU] )
VAR Ant = CALCULATE ( SUM ( Series[PrecioExpUYU] ), DATEADD ( Calendario[Date], -12, MONTH ) )
RETURN
    IF ( NOT ISBLANK ( Act ) && NOT ISBLANK ( Ant ), DIVIDE ( Act, Ant ) - 1 )
```

**Exportación en pesos, mes anterior %** · formato `+0.0%;-0.0%;0.0%`

La variación del precio de exportación del mes anterior: es la que más se parece a la del súper.

```dax
Exportación en pesos, mes anterior % =
CALCULATE ( [Exportación en pesos %], DATEADD ( Calendario[Date], -1, MONTH ) )
```

**Dólar promedio** · formato `0.00`

```dax
Dólar promedio =
AVERAGE ( Series[Dolar] )
```

### Año a año

**Súper, año %** · formato `+0.0%;-0.0%;0.0%`

Variación del promedio anual contra el promedio del año anterior. Solo entre años con los 12 meses.

```dax
Súper, año % =
VAR A = MAX ( Calendario[Año] )
VAR Act = CALCULATE ( AVERAGE ( Series[IPCCarneVacuna] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A )
VAR Ant = CALCULATE ( AVERAGE ( Series[IPCCarneVacuna] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A - 1 )
VAR MesesAct = CALCULATE ( COUNT ( Series[IPCCarneVacuna] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A )
VAR MesesAnt = CALCULATE ( COUNT ( Series[IPCCarneVacuna] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A - 1 )
RETURN
    IF ( MesesAct = 12 && MesesAnt = 12, DIVIDE ( Act, Ant ) - 1 )
```

**Exportación en pesos, año %** · formato `+0.0%;-0.0%;0.0%`

```dax
Exportación en pesos, año % =
VAR A = MAX ( Calendario[Año] )
VAR Act = CALCULATE ( AVERAGE ( Series[PrecioExpUYU] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A )
VAR Ant = CALCULATE ( AVERAGE ( Series[PrecioExpUYU] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A - 1 )
VAR MesesAct = CALCULATE ( COUNT ( Series[PrecioExpUYU] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A )
VAR MesesAnt = CALCULATE ( COUNT ( Series[PrecioExpUYU] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A - 1 )
RETURN
    IF ( MesesAct = 12 && MesesAnt = 12, DIVIDE ( Act, Ant ) - 1 )
```

**Exportación en dólares, año %** · formato `+0.0%;-0.0%;0.0%`

```dax
Exportación en dólares, año % =
VAR A = MAX ( Calendario[Año] )
VAR Act = CALCULATE ( AVERAGE ( Series[PrecioExpUSD] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A )
VAR Ant = CALCULATE ( AVERAGE ( Series[PrecioExpUSD] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A - 1 )
VAR MesesAct = CALCULATE ( COUNT ( Series[PrecioExpUSD] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A )
VAR MesesAnt = CALCULATE ( COUNT ( Series[PrecioExpUSD] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A - 1 )
RETURN
    IF ( MesesAct = 12 && MesesAnt = 12, DIVIDE ( Act, Ant ) - 1 )
```

**Inflación general, año %** · formato `+0.0%;-0.0%;0.0%`

```dax
Inflación general, año % =
VAR A = MAX ( Calendario[Año] )
VAR Act = CALCULATE ( AVERAGE ( Series[IPCGeneral] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A )
VAR Ant = CALCULATE ( AVERAGE ( Series[IPCGeneral] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A - 1 )
VAR MesesAct = CALCULATE ( COUNT ( Series[IPCGeneral] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A )
VAR MesesAnt = CALCULATE ( COUNT ( Series[IPCGeneral] ), REMOVEFILTERS ( Calendario ), Calendario[Año] = A - 1 )
RETURN
    IF ( MesesAct = 12 && MesesAnt = 12, DIVIDE ( Act, Ant ) - 1 )
```

### Prueba del azar

**Relación real** · formato `0.00`

Correlación entre las variaciones del súper y del precio de exportación en pesos del mes anterior (2012-2025).

```dax
Relación real =
CALCULATE ( MAX ( Rezagos[CorrPesos] ), Rezagos[Meses] = 1 )
```

**Relación en pesos** · formato `0.00`

```dax
Relación en pesos =
MAX ( Rezagos[CorrPesos] )
```

**Relación en dólares** · formato `0.00`

```dax
Relación en dólares =
MAX ( Rezagos[CorrDolares] )
```

**Relación al azar** · formato `0.00`

Correlación con la serie de exportación corrida en el tiempo: lo que daría el azar.

```dax
Relación al azar =
MAX ( PruebaAzar[Correlacion] )
```

**Máximo del azar** · formato `0.000`

```dax
Máximo del azar =
CALCULATE ( MAX ( PruebaAzar[Correlacion] ), REMOVEFILTERS ( PruebaAzar ) )
```

**Veces que el azar alcanzó la relación real** · formato `0`

```dax
Veces que el azar alcanzó la relación real =
VAR Real = [Relación real]
RETURN
    CALCULATE ( COUNTROWS ( PruebaAzar ), PruebaAzar[Correlacion] >= Real ) + 0
```

**Pruebas al azar** · formato `0`

```dax
Pruebas al azar =
CALCULATE ( COUNTROWS ( PruebaAzar ), REMOVEFILTERS ( PruebaAzar ) )
```

### Textos

**Fuentes (texto)**

```dax
Fuentes (texto) =
"INE, BROU e INAC · 2010 a 2026"
```
