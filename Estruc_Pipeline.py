import pandas as pd
import re
import bcrypt
import string
import secrets

# Leer con encoding correcto
df = pd.read_csv('usuarios_ecommerce.csv', encoding='latin-1')

# Limpiar nombres de columnas
df.columns = df.columns.str.strip()

print("Columnas originales:")
print(df.columns.tolist())

# Mapeo de reemplazos para caracteres corruptos
replacements = {
    'CrÃ©dito': 'Credito',
    'DÃ©bito': 'Debito',
    'Ã©': 'e',
    'Ã³': 'o',
    'Ã¡': 'a',
    'Ã ': 'a',
    'Ã±': 'n',
    'Â': '',
    'Ã': ''
}

# Aplicar a todas las columnas de tipo string
for col in df.columns:
    if df[col].dtype == 'object':
        for old, new in replacements.items():
            df[col] = df[col].str.replace(old, new, regex=False)

print("\nColumnas limpias:")
print(df.columns.tolist())
print("\nPrimeras filas limpias:")
print(df.head())

# Filtrar y ordenar
df_filtrado = df.sort_values('Nombre_Completo', ascending=True).copy()

# Transformar fechas
df_filtrado['Fecha_Registro'] = pd.to_datetime(df_filtrado['Fecha_Registro'], errors='coerce')

# Convertir columnas sensibles a string
columnas_sensibles = ['Cedula', 'Numero_Telefono', 'Numero_Tarjeta_Ultimos4']

for columna in columnas_sensibles:
    if columna in df_filtrado.columns:
        df_filtrado[columna] = df_filtrado[columna].astype(str).str.strip()
        print(f"OK - {columna} convertida a string")
    else:
        print(f"NO ENCONTRADA - {columna}")

print(f"Total de registros: {len(df_filtrado)}")

#-------------------------------------------------Enmascarar Datos---------------------------------------------------------

#------Hasheo de contraseña-----------
def generar_contrasena(longitud=12):
    caracteres = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(caracteres) for _ in range(longitud))

# Hashear con bcrypt
def hashear_contrasena(contrasena):
    return bcrypt.hashpw(contrasena.encode(), bcrypt.gensalt()).decode() # Hashea contraseña utilizando salt 

# Aplicar a cada usuario
df['Contraseña_Temporal'] = [generar_contrasena() for _ in range(len(df))]
df['Contraseña_Hash'] = df['Contraseña_Temporal'].apply(hashear_contrasena)

# Guardar sin las contraseñas en texto plano
df_guardar = df.drop('Contraseña_Temporal', axis=1)
df_guardar.to_csv('Usuarios_Seguro.csv', index=False, encoding='utf-8')

print("Usuarios guardados con contraseñas hasheadas")

#-------Datos personales-------


