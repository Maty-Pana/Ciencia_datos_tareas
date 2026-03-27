import pandas as pd

DEPORTES_VALIDOS = {
    "Atletismo":"atletismo",
    "Atletismo":"ATLETISMO",
    "Boxeo":"boxeo",
    "Boxeo":"BOXEO",
    "Natació":"natació",
    "Natació":"natación",
    "Natació":"NATACIÓN",
    "Natació":"Natación",
    "Natació":"natacion",
    "Natació":"Natacion",
    "Voleibol":"voleibol",
    "Voleibol":"VOLEIBOL",
    "Voleibol":"volleyball",
    "Voleibol":"Volleyball",
    "Tenis":"tenis",
    "Tenis":"Tennis",
    "Tenis":"tennis",
    "Tenis":"TENIS",
    "Fútbol":"fútbol",
    "Fútbol":"Futbol",
    "Fútbol":"FUTBOL",
    "Fútbol":"futbol",
    "Fútbol":"FÚTBOL",
    "Ciclismo":"ciclismo",
    "Ciclismo":"ciclismo ",
    "Ciclismo":"CICLISMO",
    "Baloncesto":"BALONCESTO",
    "Baloncesto":"Basketball",
    "Baloncesto":"baloncesto",
    "Baloncesto":"basketball",
    "Rugby":"RUGBY",
    "Rugby":"rugby",
}

def limpiar_datos(df: pd.DataFrame) -> pd.DataFrame:
    
    # normalizar nombres de columnas
    df = df.copy()
    df.columns = df.columns.str.lower().str.strip()

    # normalizar nombre de deporte
    df["deporte"] = (
        df["deporte"]
        .str.lower()
        .str.strip()
        .map(DEPORTES_VALIDOS)
    )

    # Convertir peso_kg a float, reemplazar coma por punto
    for col in ["peso_kg"]:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace(",", ".", regex=False)
            .pipe(pd.to_numeric, errors="coerce")
        )

    #Convertir columnas a numericas (edad, altura frecuencia BPM)
    for col in ["edad","altura_cm","frecuencia_cardiaca_bpm"]:
        df[col]= df[col].pipe(pd.to_numeric, errors="coerce")

    # Eliminar Columnas duplicadas
    df = df.drop_duplicates()

    #Detectar y eliminar outliers en peso_kg y horas_entrenamiento usando el método IQR.
    for col in ["peso_kg", "horas_entrenamiento_semana"]:
        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1
        limite_inferior = q1 -1.5*iqr
        limite_superior = q3 +1.5*iqr
        df = df[(df[col] >= limite_inferior) & (df[col] <= limite_superior)]

    # Imputar los valores nulos restantes con la media de cada columna numérica.
    for col in ["edad","altura_cm","frecuencia_cardiaca_bpm"]:
         df[col] = df[col].fillna(df[col].mean())
    return df