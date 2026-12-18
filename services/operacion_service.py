from database import conectar_db
from models.operacion import Operacion

def registrar_ingreso(fecha,descripcion,monto,cuenta_id):
    
    operacion = Operacion(
        fecha=fecha,
        tipo="ingreso",
        descripcion=descripcion,
        monto_destino=monto,
        cuenta_destino_id=cuenta_id
    )
    
    conexion = conectar_db()
    cursor = conexion.cursor()
    
    cursor.execute("""
        INSERT INTO operaciones (fecha,tipo,descripcion,monto_destino,cuenta_destino_id)
        VALUES (?,?,?,?,?)
    """, (
        operacion.fecha,
        operacion.tipo,
        operacion.descripcion,
        operacion.monto_destino,
        operacion.cuenta_destino_id))
    
    operacion_id = cursor.lastrowid
    
    conexion.commit()
    conexion.close()
    
    return operacion_id

def registrar_gasto(fecha,descripcion,monto,cuenta_id):
    
    operacion = Operacion(
        fecha=fecha,
        tipo="gasto",
        descripcion=descripcion,
        monto_origen=monto,
        cuenta_origen_id=cuenta_id
    )
    
    conexion = conectar_db()
    cursor = conexion.cursor()
    
    cursor.execute("""
        INSERT INTO operaciones (fecha,tipo,descripcion,monto_origen,cuenta_origen_id)
        VALUES (?,?,?,?,?)
    """, (
        operacion.fecha,
        operacion.tipo,
        operacion.descripcion,
        operacion.monto_origen,
        operacion.cuenta_origen_id))
    
    operacion_id = cursor.lastrowid
    
    conexion.commit()
    conexion.close()
    
    return operacion_id

def registrar_transferencia(fecha,descripcion,monto,cuenta_origen_id,cuenta_destino_id):
    
    operacion = Operacion(
        fecha=fecha,
        tipo="transferencia",
        descripcion=descripcion,
        monto_origen=monto,
        monto_destino=monto,
        cuenta_origen_id=cuenta_origen_id,
        cuenta_destino_id=cuenta_destino_id
    )
    
    conexion = conectar_db()
    cursor = conexion.cursor()
    
    cursor.execute("""
        INSERT INTO operaciones (fecha,tipo,descripcion,monto_origen,cuenta_origen_id,monto_destino,cuenta_destino_id)
        VALUES (?,?,?,?,?,?,?)
    """, (
        operacion.fecha,
        operacion.tipo,
        operacion.descripcion,
        operacion.monto_origen,
        operacion.cuenta_origen_id,
        operacion.monto_destino,
        operacion.cuenta_destino_id))
    
    operacion_id = cursor.lastrowid
    
    conexion.commit()
    conexion.close()
    
    return operacion_id

def registrar_conversion(fecha,descripcion,monto_origen,monto_destino,cuenta_origen_id,cuenta_destino_id):
    
    operacion = Operacion(
        fecha=fecha,
        tipo="conversion",
        descripcion=descripcion,
        monto_origen=monto_origen,
        monto_destino=monto_destino,
        cuenta_origen_id=cuenta_origen_id,
        cuenta_destino_id=cuenta_destino_id
    )
    
    conexion = conectar_db()
    cursor = conexion.cursor()
    
    cursor.execute("""
        INSERT INTO operaciones (fecha,tipo,descripcion,monto_origen,cuenta_origen_id,monto_destino,cuenta_destino_id)
        VALUES (?,?,?,?,?,?,?)
    """, (
        operacion.fecha,
        operacion.tipo,
        operacion.descripcion,
        operacion.monto_origen,
        operacion.cuenta_origen_id,
        operacion.monto_destino,
        operacion.cuenta_destino_id))
    
    operacion_id = cursor.lastrowid
    
    conexion.commit()
    conexion.close()
    
    return operacion_id

def obtener_operaciones_por_cuenta(cuenta_id):
    
    conexion = conectar_db()
    cursor = conexion.cursor()
    
    operaciones = cursor.execute("""
        SELECT *
        FROM operaciones
        WHERE cuenta_origen_id = ?
        OR cuenta_destino_id = ?
        ORDER BY fecha
    """, (cuenta_id, cuenta_id)).fetchall()
    
    lista_operaciones = []
    
    for operacion in operaciones:
        nueva_operacion = Operacion(
            fecha=operacion[1],
            tipo=operacion[2],
            descripcion=operacion[3],
            monto_origen=operacion[4],
            monto_destino=operacion[5],
            cuenta_origen_id=operacion[6],
            cuenta_destino_id=operacion[7],
            id=operacion[0]
        )
        
        lista_operaciones.append(nueva_operacion)
        
    conexion.close()
    
    return lista_operaciones

def obtener_todas_las_operaciones():
    
    conexion = conectar_db()
    cursor = conexion.cursor()
    
    operaciones = cursor.execute("""
            SELECT *
            FROM operaciones
            ORDER BY fecha
        """).fetchall()
        
    lista_operaciones = []
        
    for operacion in operaciones:
        nueva_operacion = Operacion(
            fecha=operacion[1],
            tipo=operacion[2],
            descripcion=operacion[3],
            monto_origen=operacion[4],
            monto_destino=operacion[5],
            cuenta_origen_id=operacion[6],
            cuenta_destino_id=operacion[7],
            id=operacion[0]
        )
            
        lista_operaciones.append(nueva_operacion)
            
    conexion.close()
        
    return lista_operaciones

def obtener_operaciones(tipo=None,cuenta_id=None,fecha_inicio=None,fecha_fin=None):
    
    conexion = conectar_db()
    cursor = conexion.cursor()
    
    consulta = """
        SELECT 
            operaciones.*,
            origen.nombre AS nombre_origen,
            destino.nombre AS nombre_destino
        FROM operaciones
        LEFT JOIN cuentas AS origen
            ON operaciones.cuenta_origen_id = origen.id
        LEFT JOIN cuentas AS destino
            ON operaciones.cuenta_destino_id = destino.id
        WHERE 1=1
    """
    
    parametros = []
    
    if tipo is not None:
        consulta += " AND tipo = ?"
        parametros.append(tipo)
    
    if cuenta_id is not None:
        consulta += " AND (cuenta_origen_id = ? OR cuenta_destino_id = ?)"
        parametros.append(cuenta_id)
        parametros.append(cuenta_id)
    
    if fecha_inicio is not None:
        consulta += " AND fecha >= ?"
        parametros.append(fecha_inicio)
    
    if fecha_fin is not None:
        consulta += " AND fecha <= ?"
        parametros.append(fecha_fin)
    
    consulta += " ORDER BY fecha"
    
    operaciones = cursor.execute(consulta, parametros).fetchall()
    
    lista_operaciones = []
    
    for operacion in operaciones:
        nueva_operacion = Operacion(
            fecha=operacion[1],
            tipo=operacion[2],
            descripcion=operacion[3],
            monto_origen=operacion[4],
            monto_destino=operacion[5],
            cuenta_origen_id=operacion[6],
            cuenta_destino_id=operacion[7],
            nombre_origen=operacion[8],
            nombre_destino=operacion[9],
            id=operacion[0]
        )
        
        lista_operaciones.append(nueva_operacion)
        
    conexion.close()
        
    return lista_operaciones