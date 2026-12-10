"""Funciones reutilizables del proyecto Vanguard A/B Test."""
import pandas as pd

ORDEN_PASOS = {"start": 0, "step_1": 1, "step_2": 2, "step_3": 3, "confirm": 4}
PASOS = list(ORDEN_PASOS)


def cargar_web_data(ruta_pt1, ruta_pt2):
    """Une pt_1 y pt_2, elimina duplicados exactos y convierte date_time a fecha."""
    web = pd.concat([pd.read_csv(ruta_pt1), pd.read_csv(ruta_pt2)], ignore_index=True)
    web = web.drop_duplicates().reset_index(drop=True)
    web["date_time"] = pd.to_datetime(web["date_time"])
    return web.sort_values(["client_id", "visit_id", "date_time"]).reset_index(drop=True)


def marcar_retrocesos(web):
    """Añade step_num y retroceso (True si el paso es anterior al previo en la misma visita)."""
    web = web.copy()
    web["step_num"] = web["process_step"].map(ORDEN_PASOS)
    anterior = web.groupby("visit_id")["step_num"].shift(1)
    web["retroceso"] = web["step_num"] < anterior
    return web


def marcar_confirm_incompleto(web):
    """Añade confirm_incompleto (visita con confirm pero sin todos los pasos)."""
    web = web.copy()
    pasos = web.groupby("visit_id")["process_step"].apply(set)
    incompletas = pasos[pasos.apply(lambda s: "confirm" in s and s != set(PASOS))].index
    web["confirm_incompleto"] = web["visit_id"].isin(incompletas)
    return web


def completion_rate_por_cliente(df, grupo="Variation"):
    """% de clientes de cada grupo que llega a confirm al menos una vez."""
    clientes = df[["client_id", grupo]].drop_duplicates()
    completados = df.loc[df["process_step"] == "confirm", "client_id"].unique()
    clientes["completado"] = clientes["client_id"].isin(completados)
    return clientes.groupby(grupo)["completado"].mean() * 100


def embudo_por_grupo(df, grupo="Variation"):
    """% de clientes de cada grupo que alcanza cada paso."""
    embudo = df.groupby([grupo, "process_step"])["client_id"].nunique().unstack()[PASOS]
    total = df.groupby(grupo)["client_id"].nunique()
    return embudo.div(total, axis=0) * 100


def conversion_paso_a_paso(df, grupo="Variation"):
    """% de clientes que, habiendo llegado a un paso, llega también al siguiente."""
    embudo = df.groupby([grupo, "process_step"])["client_id"].nunique().unstack()[PASOS]
    return (embudo / embudo.shift(axis=1) * 100).iloc[:, 1:]
