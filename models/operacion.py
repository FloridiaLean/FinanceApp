class Operacion:
    
    def __init__(self,fecha,tipo,descripcion,monto_origen=None,monto_destino=None,cuenta_origen_id=None,cuenta_destino_id=None,nombre_origen=None,
nombre_destino=None,id=None):
        
        self.fecha = fecha
        self.tipo = tipo
        self.descripcion = descripcion
        self.monto_origen = monto_origen
        self.monto_destino = monto_destino
        self.cuenta_origen_id = cuenta_origen_id
        self.cuenta_destino_id = cuenta_destino_id
        self.nombre_origen = nombre_origen
        self.nombre_destino = nombre_destino
        self.id = id