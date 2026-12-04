import sqlite3

def conectar_db():
    
    conexion = sqlite3.connect("database.db")
    
    return conexion

def crear_tabla_cuentas():
    
    conexion = conectar_db()
    
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS cuentas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            moneda TEXT NOT NULL,
            saldo_inicial REAL NOT NULL,
            activa INTEGER NOT NULL DEFAULT 1
            )
    """)
    
    conexion.commit()
    
    conexion.close()

if __name__ == "__main__":
    crear_tabla_cuentas()
    print("Tabla de cuentas creada correctamente")