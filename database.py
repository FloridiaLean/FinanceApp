import sqlite3

def conectar_db():
    
    conexion = sqlite3.connect("database.db")
    conexion.execute("PRAGMA foreign_keys = ON;")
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

def crear_tabla_operaciones():
    
    conexion = conectar_db()
    
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS operaciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            tipo TEXT NOT NULL,
            descripcion TEXT NOT NULL,
            monto_origen REAL,
            monto_destino REAL,
            cuenta_origen_id INTEGER,
            cuenta_destino_id INTEGER,
            
            FOREIGN KEY (cuenta_origen_id) REFERENCES cuentas(id),
            FOREIGN KEY (cuenta_destino_id) REFERENCES cuentas(id)
            )
    """)
    
    conexion.commit()   
    
    conexion.close()