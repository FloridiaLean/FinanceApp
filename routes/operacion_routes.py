from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)
from services.cuenta_service import (
    obtener_cuentas,
    obtener_cuentas_con_saldos
)
from services.operacion_service import (
    registrar_ingreso,
    registrar_gasto,
    registrar_transferencia,
    registrar_conversion,
    obtener_operaciones
)
operacion_bp = Blueprint("operaciones", __name__)

@operacion_bp.route("/operaciones", methods=["GET","POST"])
def operaciones():
    
    if request.method == "POST":
        
        fecha = request.form.get("fecha")
        tipo = request.form.get("tipo")
        descripcion = request.form.get("descripcion")
        
        try:
            monto = float(request.form.get("monto"))
            cuenta_id = int(request.form.get("cuenta_id"))
            
            if tipo in ["transferencia", "conversion"]:
                cuenta_destino_id = int(request.form.get("cuenta_destino_id"))
                
            if tipo == "conversion":
                monto_destino = float(request.form.get("monto_destino"))
                
        except ValueError:
            flash("Los datos ingresados no son válidos", "error")
            return redirect(url_for("operaciones.operaciones"))
        
        if tipo == "ingreso":
            registrar_ingreso(fecha,descripcion,monto,cuenta_id)
        elif tipo == "gasto":
            registrar_gasto(fecha,descripcion,monto,cuenta_id)
        elif tipo == "transferencia":
            registrar_transferencia(fecha,descripcion,monto,cuenta_id,cuenta_destino_id)
        elif tipo == "conversion":
            registrar_conversion(fecha,descripcion,monto,monto_destino,cuenta_id,cuenta_destino_id)
        else:
            flash("Tipo de operación no válido", "error")
            return redirect(url_for("operaciones.operaciones"))
        
        flash("Operación registrada correctamente", "success")
        return redirect(url_for("operaciones.operaciones"))
        
    cuentas = obtener_cuentas()
    saldos = obtener_cuentas_con_saldos()
    
    tipo = request.args.get("tipo")
    
    cuenta_id = request.args.get("cuenta_id")
    if cuenta_id:
        cuenta_id = int(cuenta_id)
        
    fecha_inicio = request.args.get("fecha_inicio")
    fecha_fin = request.args.get("fecha_fin")
    
    operaciones = obtener_operaciones(tipo=tipo,cuenta_id=cuenta_id,fecha_inicio=fecha_inicio,fecha_fin=fecha_fin)
    
    return render_template("operaciones/index.html", cuentas=cuentas,operaciones=operaciones,saldos=saldos)