# Del puerto al súper · tablero en Power BI

Si afuera pagan más por la carne uruguaya, ¿acá la pagamos más cara? Tablero de 4 páginas que cruza 14 años del precio de exportación de la carne bovina con el precio de la carne vacuna en el súper, y pone a prueba si la relación es real o casualidad.

## Lo que muestran los datos

Sí, y no es casualidad. Entre 2012 y 2025, la variación del precio de la carne vacuna en el súper se parece mucho a la del precio de exportación en pesos del mes anterior: la relación es de 0,83 en una escala de 0 a 1.

Para saber si eso podía ser azar, corrí una serie contra la otra 121 veces, para que coincidieran meses sin relación. Lo máximo que dio el azar fue 0,32.

La relación es más fuerte en pesos (0,83) que en dólares (0,63): el tipo de cambio es parte de la historia. Y el súper acompaña la dirección, pero se mueve menos: en 2025 el precio de exportación en pesos subió 21,1% y la carne en el súper 11,5%.

Que se muevan juntas no prueba que una cause la otra: puede haber algo detrás de las dos.

![Lámina del capítulo 3](capturas/vista-previa.png)

> Lámina del post de LinkedIn, dibujada con los mismos datos del tablero. Las capturas de Power BI se suman al guardar el .pbix.

## Páginas

1. **Se mueven juntas, con un mes de diferencia:** las dos variaciones mes a mes, con la relación y el resultado de la prueba del azar.
2. **El azar no llega ni a la mitad:** la relación que aparece corriendo una serie contra la otra, contra la relación real.
3. **En pesos se parecen más que en dólares:** la relación según los meses de diferencia y el dólar promedio.
4. **Acá se mueve, pero menos que afuera:** variación de los promedios anuales de exportación, súper e inflación general.

## Fuentes

- Instituto Nacional de Estadística (INE): IPC base octubre 2022 (productos de carne vacuna, ponderados) y su serie anterior base diciembre 2010 (familia «Carne fresca de vacuno»), empalmadas en octubre de 2022: https://www.gub.uy/instituto-nacional-estadistica/datos-y-estadisticas/estadisticas/series-historicas-ipc-base-diciembre-2010100
- INE, cotizaciones al público del dólar (BROU), promedio mensual del punto medio entre compra y venta: https://www.gub.uy/instituto-nacional-estadistica/datos-y-estadisticas/estadisticas/series-historicas-cotizacion%20monedas
- Instituto Nacional de Carnes (INAC), exportaciones mensuales de carne bovina: https://www.inac.uy/innovaportal/v/5540/37/innova.bs/exportaciones

Descargados el 22 de diciembre de 2026. El precio de exportación llega hasta diciembre de 2025; el IPC y el dólar hasta noviembre de 2026.

## Método

- Variación contra el mismo mes del año anterior, para sacar la estacionalidad.
- Relación: correlación de Pearson entre las dos variaciones, de enero de 2012 a enero de 2026 (169 meses), con el precio de exportación del mes anterior.
- Prueba del azar: la misma correlación con la serie de exportación corrida de 24 a 144 meses (`scripts/prueba_azar.py`).

## Cómo está armado

| Carpeta | Qué tiene |
|---|---|
| `datos/` | Los CSV que carga el tablero |
| `pbip/` | El proyecto de Power BI (modelo TMDL e informe PBIR) |
| `scripts/` | Los scripts de Python que preparan los datos y generan el proyecto |
| `docs/modelo-y-medidas.md` | Tablas, relaciones y el DAX de cada medida |
| `tema/` | Tema de Power BI y monograma |

Para abrirlo, seguí [`GUIA-paso-a-paso.md`](GUIA-paso-a-paso.md). El proyecto se generó con `scripts/build_pbip.py` y después `scripts/aplicar_marca.py`, que aplica la identidad visual: franja verde con el monograma, acentos dorados y tipografía Roboto.

## Parte de la serie «Kilos y pesos»

Seis tableros con datos públicos que desarman totales que parecen simples: ¿se vendió más, o se vendió más caro?

| Capítulo | Tablero | Pregunta |
|---|---|---|
| 1 | [Exportaciones de carne](https://github.com/jpberitan-data/exportaciones-carne-uruguay) | ¿El récord de 2025 fue de toneladas o de precio? |
| 2 | [Inflación de alimentos](https://github.com/jpberitan-data/inflacion-alimentos-uruguay) | ¿Qué empuja la inflación, y por qué la carne? |
| 3 | [Del puerto al súper](https://github.com/jpberitan-data/del-puerto-al-super) | Si afuera pagan más por la carne, ¿acá la pagamos más cara? |
| 4 | [Ventas de un comercio online](https://github.com/jpberitan-data/ventas-retail-online) | ¿Creció por más pedidos o por más ticket? |
| 5 | [Concentración de compradores](https://github.com/jpberitan-data/concentracion-de-compradores) | ¿Cuánto se depende de los clientes más grandes? |
| 6 | [Plantilla de precio, volumen y mezcla](https://github.com/jpberitan-data/plantilla-precio-volumen-mezcla) | ¿Cómo desarmar cualquier total en tres efectos? |

## Contacto

[LinkedIn](https://www.linkedin.com/in/jpberitan-data/)
