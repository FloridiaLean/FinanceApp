from services.cuenta_service import (
    obtener_cuenta_por_id,
    actualizar_cuenta
)

cuenta = obtener_cuenta_por_id(1)

if cuenta:
    cuenta.nombre = "Mercado Pago Principal"
    cuenta.saldo_inicial = 200000
    
    resultado = actualizar_cuenta(1, cuenta)
    
    print("Cuenta actualizada:", resultado)