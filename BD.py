import pandas as pd
import mysql.connector

df = pd.read_csv('Usuarios_Seguro.csv', encoding='utf-8')

print("Columnas del CSV:")
print(df.columns.tolist())
print("\nPrimera fila:")
print(df.iloc[0])

conexion = mysql.connector.connect(
    host='localhost',
    user='root',
    database='ecommerce',
    charset='utf8mb4'
)

cursor = conexion.cursor()

insertados = 0
errores = 0

for _, row in df.iterrows():
    sql = """
    INSERT INTO usuarios 
    (Nombre_Completo, Cedula, Numero_Telefono, Correo_Electronico, 
     Tipo_Pago, Numero_Tarjeta_Ultimos4, Banco, Fecha_Registro, Pais, Contraseña, Contrasena_Hash) 
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    
    try:
        cursor.execute(sql, (
            row['Nombre_Completo'],
            row['Cedula'],
            row['Numero_Telefono'],
            row['Correo_Electronico'],
            row['Tipo_Pago'],
            row['Numero_Tarjeta_Ultimos4'],
            row['Banco'],
            row['Fecha_Registro'],
            row['Pais'],
            row['Contraseña'],  # Con tilde
            row['Contrasena_Hash']
        ))
        insertados += 1
    except mysql.connector.Error as e:
        print(f"Error: {e}")
        errores += 1
        continue

conexion.commit()
print(f"\nOK: {insertados} usuarios importados")
print(f"Errores: {errores}")

cursor.close()
conexion.close()