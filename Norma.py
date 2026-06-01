# ============================================
#          LIMPIEZA DE DATOS
# ============================================

# Importar librerías
import pandas as pd
import numpy as np

# --------------------------------------------
# Cargar base de datos
# --------------------------------------------

# Nombre del base de datos
df = pd.read_csv('VAH30.csv')

# Mostrar inf/ormación general
print("Dimensiones originales:")
print(df.shape)

print("\nPrimeros registros:")
print(df.head())

# --------------------------------------------
# Verificar valores nulos
# --------------------------------------------

print("\nValores nulos por columna:")
print(df.isnull().sum())

# Eliminar filas con valores nulos
df = df.dropna()

# --------------------------------------------
# Eliminar registros duplicados
# --------------------------------------------

duplicados = df.duplicated().sum()
print(f"\nRegistros duplicados encontrados: {duplicados}")

df = df.drop_duplicates()

# --------------------------------------------
# Conversión de datos numéricos
# --------------------------------------------

columnas_numericas = [
    'Ecell_V',
    'I_mA',
    'EnergyCharge_W_h',
    'QCharge_mA_h',
    'EnergyDischarge_W_h',
    'QDischarge_mA_h',
    'Temperature__C'
]

for col in columnas_numericas:

    # Convertir a numérico
    df[col] = pd.to_numeric(df[col], errors='coerce')

    # Redondear a 4 decimales
    df[col] = df[col].round(4)

# --------------------------------------------
# Eliminar valores NaN
# --------------------------------------------

df = df.dropna()


# --------------------------------------------
# Eliminación de valores atípicos (Outliers)
# Método IQR
# --------------------------------------------

for col in columnas_numericas:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR

    df = df[
        (df[col] >= limite_inferior) &
        (df[col] <= limite_superior)
    ]

print("\nDimensiones después de limpieza:")
print(df.shape)

# --------------------------------------------
# Reiniciar índices
# --------------------------------------------

df.reset_index(drop=True, inplace=True)

# --------------------------------------------
# Guardar base de datos limpia
# --------------------------------------------

df.to_csv('VAH01_Norma.csv', index=False)

print("\nProceso de limpieza completado.")
print("Archivo guardado como: VAH30_Norma.csv")