import pandas as pd

def resumen_general(df):
    resumen={
        "Total Estudiantes": len(df),
        "Promedio General": df["nota"].mean(),
        "Nota Minima": df["nota"].min(),
        "Nota Maxima": df["nota"].max()}
    return pd.Series(resumen)

#metodo que retorna el promedio por carrera
def promedio_por_carrera(df):
    return (
        df.groupby("carrera")["nota"].mean()
        .round(2)
        .reset_index()
        .rename(columns={"nota":"Promedio"})
        .sort_values("Promedio", ascending=False)
    )