from services.cuenta_service import obtener_saldo_actual
from services.operacion_service import (
    obtener_operaciones,
    obtener_todas_las_operaciones,
    registrar_ingreso,
    registrar_gasto,
    registrar_transferencia,
    registrar_conversion,
    obtener_operaciones_por_cuenta)

#ingreso_id = registrar_ingreso("2023-06-01","Ingreso de prueba",1000,9)
#gasto_id = registrar_gasto("2023-06-01","Gasto de prueba",500,9)
#transferencia_id = registrar_transferencia("2023-06-01","Transferencia de prueba",500,9,10)
#conversion_id = registrar_conversion("2023-06-01","Conversion de prueba",500,500,9,10)

#print("Ingreso registrado con ID:", ingreso_id)
#print("Gasto registrado con ID:", gasto_id)
#print("Transferencia registrada con ID:", transferencia_id)
#print("Conversion registrada con ID:", conversion_id)

operaciones = obtener_operaciones_por_cuenta(9)

for operacion in operaciones:
    print(
        operacion.id,
        operacion.fecha,
        operacion.tipo,
        operacion.descripcion,
        operacion.monto_origen,
        operacion.monto_destino,
        operacion.cuenta_origen_id,
        operacion.cuenta_destino_id
    )

saldo = obtener_saldo_actual(9)
print(f"Saldo actual: {saldo}")

operaciones = obtener_todas_las_operaciones()

for operacion in operaciones:
    print(
        operacion.id,
        operacion.fecha,
        operacion.tipo,
        operacion.descripcion
    )

print("Operaciones filtradas por tipo:")

operaciones = obtener_operaciones(tipo="ingreso")

for operaciones in operaciones:
    print(
        operaciones.id,
        operaciones.fecha,
        operaciones.tipo,
        operaciones.descripcion
    )