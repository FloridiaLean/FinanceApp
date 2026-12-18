class Cuenta:
    def __init__(self,nombre,moneda,saldo_inicial,id=None,activa=1):
        
        self.id = id
        self.nombre = nombre
        self.moneda = moneda
        self.saldo_inicial = saldo_inicial
        self.activa = activa
    
    def __str__(self):
        return (
            f"Cuenta: {self.nombre}\n"
            f"Moneda: {self.moneda}\n"
            f"Saldo_inicial: {self.saldo_inicial}"
        )