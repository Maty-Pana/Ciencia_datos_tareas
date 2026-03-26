import pandas as pd

CARRERAS_VALIDAS = {
    "ing. informatica":"Ingeniería en Informática",
    "ingeniería en informática":"Ingeniería en Informática",
    "analista programador":"Analista Programador",
    "data science":"Data Science",
    "ingeniería en redes":"Ingeniería en Redes",
}

NOTA_MIN = 1.0
NOTA_MAX = 7.0

def limpiar_datos(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # normalizar nombres de columnas
    df.columns = df.columns.str.lower().str.strip()

    # validar columnas requeridas
    requeridas = {"nota_1", "nota_2", "nota_3", "carrera", "nombre"}
    faltantes = requeridas - set(df.columns)
    if faltantes:
        raise ValueError(f"Columnas faltantes: {faltantes}")

    # limpiar espacios en valores de texto
    for col in ["nombre", "carrera"]:
        df[col] = df[col].str.strip()
    
    # normalizar nombres de carreras
    df["carrera"] = (
        df["carrera"]
        .str.lower()
        .str.strip()
        .map(CARRERAS_VALIDAS)
    )
    # convertir notas: reemplazar comas decimal y convertir a float
    for col in ["nota_1", "nota_2", "nota_3"]:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace(",", ".", regex=False)
            .pipe(pd.to_numeric, errors="coerce")        )

    # validar notas en rango permitido
    for col in ["nota_1", "nota_2", "nota_3"]:
        df[col]= df[col].where(df[col].between(NOTA_MIN, NOTA_MAX))
        
    #calcular promedio
    df["nota"]= df[["nota_1", "nota_2", "nota_3"]].mean(axis=1)

    # eliminar duplicados antes de calcular estadisticas
    df = df.drop_duplicates()

    # eliminar outlines con IQR
    q1 = df["nota"].quantile(0.25)
    q3 = df["nota"].quantile(0.75)
    iqr = q3 - q1
    li= max(q1 - 1.5 * iqr, NOTA_MIN)
    ls= min(q3 + 1.5 * iqr, NOTA_MAX)
    df = df[(df["nota"] >= li) & (df["nota"] <= ls)]

    #imputar valores faltantes con la media ya limpiada
    df["nota"] = df["nota"].fillna(df["nota"].mean())
    return df