# Econometría con los bancos del Ecuador

Curso en Python con una sola pregunta: **¿los bancos más líquidos prestan más después?** Cada lección resuelve un problema que dejó la anterior.

| # | Lección | Problema que resuelve | Estado |
|---|---|---|---|
| 1 | Regresión simple | Resumir la relación y medir su incertidumbre | Lista |
| 2 | Regresión múltiple y variable omitida | Los bancos líquidos son distintos en otras cosas | Lista |
| 3 | Inferencia robusta y bootstrap | La varianza no es constante | |
| 4 | Forma funcional: logs, cuadrados, interacciones, atípicos | La relación puede no ser una recta | |
| 5 | Panel y efectos fijos | Diferencias permanentes entre bancos y choques comunes | |
| 6 | Errores agrupados con pocos grupos | Las observaciones de un mismo banco no son independientes | |
| 7 | Series de tiempo: estacionariedad y regresión espuria | Las tendencias crean relaciones falsas | |
| 8 | Panel dinámico: Nickell y Arellano-Bond | El crédito depende de su propio pasado | |
| 9 | Proyecciones locales y VAR | El efecto cambia con el horizonte | |
| 10 | Variables instrumentales | La liquidez es una decisión del banco | |
| 11 | Diferencias en diferencias y estudio de eventos | Usar un choque común: marzo de 2020 | |
| 12 | Heterogeneidad: regresión cuantílica | El promedio esconde diferencias | |

Las lecciones 10 y 11 dependen de encontrar un instrumento y un diseño creíbles. Si no los hay, la lección mostrará por qué.

## Archivos

- `leccion_01_regresion_simple.ipynb`: notebook ejecutado, con preguntas, ejercicios y respuestas.
- `leccion_02_regresion_multiple.ipynb`: controles, sesgo por variable omitida y malos controles, con ejercicios resueltos.
- `leccion_01_mco_a_mano.xlsx`: la misma regresión con fórmulas explícitas.
- `datos/panel_bancos.csv`: panel mensual de 23 bancos, enero de 2003 a noviembre de 2026.
- `preparar_datos.py`: reconstruye los datos desde `jp1309/bancos`.

## Para usarlo

```bash
pip install jupyterlab pandas numpy scipy matplotlib statsmodels pyarrow openpyxl
```

```bash
jupyter lab
```

## Límite de los datos

El panel contiene solo 23 bancos y parece incluir únicamente los vigentes hoy. Si faltan los que cerraron, hay sesgo de supervivencia.
