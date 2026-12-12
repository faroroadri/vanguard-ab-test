# Vanguard A/B Test – Análisis del nuevo diseño digital

## Objetivo
Analizar si el nuevo diseño del proceso digital de Vanguard (grupo Test) aumenta la tasa de finalización respecto al diseño antiguo (grupo Control). Experimento: 15/03/2017 – 20/06/2017.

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
- docs/: documentación de cada fase.
- requirements.txt: librerías necesarias (`pip install -r requirements.txt`).

Los notebooks están en inglés; el README y la presentación, en español.

## Progreso
- [x] EDA y limpieza de los datos de navegación (Ilaria) – [ver detalle](docs/limpieza_web_data.md)
- [x] EDA y limpieza de los datos demográficos y del experimento (Adriana)
- [x] Integración de datasets → vanguard_integrated.csv (Adriana)
- [x] KPIs: completion rate y embudo (Ilaria)
- [x] KPIs: error rate, tiempo por paso y demografía (Adriana)
- [x] Hipótesis principal: diferencia significativa (p < 0,001), umbral del 5 % no demostrado (Ilaria)
- [ ] Hipótesis adicional, duración y sesgos (Adriana: hipótesis adicional y sesgos en el 06; falta la duración)
- [x] Dashboard en Looker Studio (Data Studio), en lugar de Tableau con la aprobación del profesor
- [ ] Presentación (15 dic)

## Equipo
- Ilaria
- Adriana

## Enlaces
- Trello: [Vanguard A/B Test](https://trello.com/b/4biAfb5m/vanguard-a-b-test)
- Dashboard (Looker Studio / Data Studio): [Vanguard Dashboard](https://datastudio.google.com/reporting/172dd4c0-7c6c-4831-b34a-bab14054b9de)
- Presentación: (pendiente)
