from database import conectar_db
from utils.validaciones import (validar_nombre,validar_moneda,validar_saldo_inicial)
from models.cuenta import Cuenta

def crear_cuenta(nombre,moneda,saldo_inicial):
    
    nombre = validar_nombre(nombre)
    moneda = validar_moneda(moneda)
    saldo_inicial = validar_saldo_inicial(saldo_inicial)
    
    conexion = conectar_db()
    
    conexion.execute("""
        INSERT INTO cuentas (nombre,moneda,saldo_inicial)
        VALUES (?,?,?)
    """, (nombre,moneda,saldo_inicial))
    
    conexion.commit()
    
    conexion.close()

def obtener_cuentas():
    
    conexion = conectar_db()
    
    resultados = conexion.execute("""
        SELECT id,nombre,moneda,saldo_inicial
        FROM cuentas
        WHERE activa = 1
    """).fetchall()
    
    cuentas = []
    
    for resultado in resultados:
        cuenta = Cuenta(
            id=resultado[0],
            nombre=resultado[1],
            moneda=(resultado[2]),
            saldo_inicial=resultado[3]
        )
        
        cuentas.append(cuenta)
        
    conexion.close()
    
    return cuentas

def obtener_cuenta_por_id(cuenta_id):
    
    conexion = conectar_db()
    
    resultado = conexion.execute("""
        SELECT id,nombre,moneda,saldo_inicial
        FROM cuentas
        WHERE id = ?
        AND activa = 1
    """, (cuenta_id,)).fetchone()
    
    cuenta = None
    
    if resultado:
        cuenta = Cuenta(
            id=resultado[0],
            nombre=resultado[1],
            moneda=(resultado[2]),
            saldo_inicial=resultado[3]
        )
        
    conexion.close()
    
    return cuenta

def editar_cuenta(cuenta_id,nuevo_nombre):
    
    nuevo_nombre = validar_nombre(nuevo_nombre)
    
    conexion = conectar_db()
    
    resultado = conexion.execute("""
        UPDATE cuentas
        SET nombre = ?
        WHERE id = ?
        AND activa = 1
    """, (
        nuevo_nombre,
        cuenta_id
    ))
    
    actualizada = resultado.rowcount > 0
    
    conexion.commit()
    conexion.close()
    
    return actualizada

def eliminar_cuenta(cuenta_id):
    
    conexion = conectar_db()
    
    resultado = conexion.execute("""
        UPDATE cuentas
        SET activa = 0
        WHERE id = ?
        AND activa = 1
    """, (cuenta_id,))
    
    eliminada = resultado.rowcount > 0
    
    conexion.commit()
    conexion.close()
    
    return eliminada