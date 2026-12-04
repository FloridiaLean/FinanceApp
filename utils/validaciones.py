def validar_nombre(nombre):
    
    if not nombre.replace(" ", "").isalpha():
            raise ValueError("Error: El nombre solo puede contener letras (sin números ni símbolos).")
        
    if not nombre or not nombre.strip():
        raise ValueError("El nombre no puede estar vacio")
    
    return nombre.strip()

def validar_moneda(moneda):
    
    try:
        moneda = moneda.upper().strip()
        if not moneda in ["USD","ARS"]:
                raise ValueError("La moneda no es válida")
            
    except AttributeError:
        raise ValueError("La moneda no es válida")
    
    return moneda

def validar_saldo_inicial(saldo_inicial):
    
    if isinstance(saldo_inicial,bool):
        raise ValueError("El saldo inicial debe ser un número.")
    
    try:
        saldo_inicial = float(saldo_inicial)
        
    except (ValueError,TypeError):
        raise ValueError("El saldo inicial debe ser un número.")
    if saldo_inicial < 0:
        raise ValueError("El saldo inicial no puede ser negativo.")
    
    return saldo_inicial