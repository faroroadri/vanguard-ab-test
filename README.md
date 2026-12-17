# Vanguard A/B Test – Análisis del nuevo diseño digital

## Objetivo
Analizar si el nuevo diseño del proceso digital de Vanguard (grupo Test) aumenta la tasa de finalización respecto al diseño antiguo (grupo Control). Experimento: 15/03/2017 – 20/06/2017.

## Pregunta principal
¿El nuevo diseño de la interfaz digital de Vanguard consigue aumentar la tasa de finalización del proceso respecto al diseño antiguo?

- Grupo Control: proceso digital tradicional (23.527 clientes).
- Grupo Test: nueva interfaz, más moderna y con mensajes de ayuda contextual (26.961 clientes).

## Datos
- df_final_web_data (pt_1 y pt_2): navegación de los clientes por el proceso.
- df_final_demo: datos demográficos.
- df_final_experiment_clients: asignación a Control/Test.

Fuente: [Ironhack – files_for_project](https://github.com/data-bootcamp-v4/lessons/tree/main/5_6_eda_inf_stats_tableau/project/files_for_project)

## Estructura del repositorio
- data/raw/: datos originales (sin modificar).
- data/processed/: datos limpios (web_data_clean, clients_clean, vanguard_integrated).
- notebooks/: análisis en Jupyter, a ejecutar en orden:
  - 01_eda_web_data.ipynb – limpieza de la navegación web.
  - 02_eda_customer_data.ipynb – limpieza de demografía y grupos.
  - 03_data_integration.ipynb – cruce por client_id → vanguard_integrated.csv.
  - 04_kpis.ipynb – completion rate y embudo Control vs Test.
  - 05_hypothesis_testing.ipynb – hipótesis principal (chi-cuadrado y z-test) y umbral del 5 %.
  - 06_error_rate_time_demographics.ipynb – error rate, tiempo por paso, demografía e hipótesis adicional (Adriana).
- src/functions.py: funciones reutilizables.
- dashboard/: dashboard en Looker Studio (Data Studio): Vanguard_Dashboard.pdf (exportación del dashboard) y data/ (CSV usados como fuente: clients, funnel_summary y step_conversion).
- presentation/: presentación final en PowerPoint (Vanguard_AB_Test_porcentaje.pptx, 17 diapositivas).
- docs/: documentación de cada fase.
- requirements.txt: librerías necesarias (`pip install -r requirements.txt`).

Los notebooks están en inglés; el README y la presentación, en español.

## Metodología y herramientas
1. Limpiar (01, 02): quitar duplicados y errores, comprobar fechas.
2. Unir (03): juntar las 3 tablas por client_id.
3. Medir (04, 06): completion rate, embudo, conversión paso a paso, retrocesos, tiempo por paso y perfil de los clientes.
4. Demostrar (05, 06): pruebas de hipótesis (chi-cuadrado, z-test de dos proporciones, Mann-Whitney) y umbral del 5 %.

Los resultados se comunican en el dashboard de Looker Studio (Data Studio) y en la presentación.

Herramientas: Python, Pandas, Matplotlib, Seaborn, SciPy, Looker Studio (Data Studio), GitHub y Trello.

## Resultados principales
- Completion rate: 65,6 % en Control y 69,3 % en Test, es decir, de 66 a 69 de cada 100 clientes. Test mejora un **+5,7 %** respecto a Control (IC 95 %: 4,4 % a 6,9 %). La diferencia es significativa (p < 0,001).
- La mayor mejora está al inicio (start → step_1: 91,0 % frente a 86,1 %). step_2 es el único paso en el que Test convierte peor (91,7 % frente a 92,5 %).
- Umbral del 5 %: la mejora observada (5,7 %) lo supera, pero no se puede demostrar estadísticamente, porque el intervalo de confianza baja hasta el 4,4 % (p = 0,150).
- Retrocesos: 6,95 % de los registros en Control y 9,29 % en Test, sobre todo al inicio.
- Conclusión: el nuevo diseño funciona mejor, pero no podemos demostrar que mejore lo suficiente como para que sea rentable. Recomendamos implantarlo por fases y revisar el paso 2.

## Presentación
Presentación final: [presentation/Vanguard_AB_Test_porcentaje.pptx](presentation/Vanguard_AB_Test_porcentaje.pptx) (17 diapositivas). Hilo de la historia:
1. El problema y la pregunta (diapositivas 1-3): ¿con el diseño nuevo termina el proceso más gente?
2. La respuesta corta (4): el nuevo diseño mejora la conversión un 5,7 %, pero aún no sabemos si compensa su coste.
3. Cómo lo hicimos (5-6): metodología en 4 pasos (limpiar, unir, medir, demostrar) y los datos.
4. Qué descubrimos (7-10): más clientes terminan, la mejora está al arrancar, el paso 2 es la excepción, retrocesos, tiempos y perfil.
5. Lo demostramos (11-13): pruebas de hipótesis, umbral del 5 % e hipótesis adicional.
6. Dashboard (14): cómo se construyó en Looker Studio (Data Studio).
7. Conclusiones (15-17): por qué no fue concluyente, recomendaciones desde marketing y cierre.

## Progreso
- [x] EDA y limpieza de los datos de navegación (Ilaria) – [ver detalle](docs/limpieza_web_data.md)
- [x] EDA y limpieza de los datos demográficos y del experimento (Adriana)
- [x] Integración de datasets → vanguard_integrated.csv (Adriana)
- [x] KPIs: completion rate y embudo (Ilaria)
- [x] KPIs: error rate, tiempo por paso y demografía (Adriana)
- [x] Hipótesis principal: diferencia significativa (p < 0,001), umbral del 5 % no demostrado (Ilaria)
- [x] Hipótesis adicional, duración del experimento y sesgos (Adriana, en el 06)
- [x] Dashboard en Looker Studio (Data Studio), en lugar de Tableau con la aprobación del profesor
- [x] Presentación final

## Equipo
- Ilaria Iannitelli
- Adriana Rojas Rodríguez

## Enlaces
- Trello: [Vanguard A/B Test](https://trello.com/b/4biAfb5m/vanguard-a-b-test)
- Dashboard (Looker Studio / Data Studio): [Vanguard Dashboard](https://datastudio.google.com/reporting/172dd4c0-7c6c-4831-b34a-bab14054b9de)
- Presentación online (Google Slides): [Vanguard A/B Test](https://docs.google.com/presentation/d/1dILpNhtc8uRxH6DYrgx7tVpdrEC5KO88/edit?usp=sharing)
- Presentación (archivo): [presentation/Vanguard_AB_Test_porcentaje.pptx](presentation/Vanguard_AB_Test_porcentaje.pptx)
- Dashboard (PDF): [dashboard/Vanguard_Dashboard.pdf](dashboard/Vanguard_Dashboard.pdf)
