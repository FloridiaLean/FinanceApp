from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)
from models.cuenta import Cuenta
from services.cuenta_service import (
    crear_cuenta,
    obtener_cuentas,
    eliminar_cuenta as eliminar_cuenta_service,
    obtener_cuenta_por_id,
    editar_cuenta,
    obtener_saldo_actual,
    obtener_cuentas_con_saldos
)

cuenta_bp = Blueprint("cuentas",__name__)

@cuenta_bp.route("/cuentas",methods=["GET","POST"])
def cuenta():   
    
    if request.method == "POST":
            nombre = request.form.get("nombre")
            moneda = request.form.get("moneda")
            saldo_inicial = request.form.get("saldo_inicial")
            
            try:
                crear_cuenta(nombre, moneda, saldo_inicial)
                
            except ValueError as error:
                flash(str(error), "error")
                
            else:
                flash("Cuenta creada correctamente", "success")
                
            return redirect(url_for("cuentas.cuenta"))
    
    cuentas = obtener_cuentas()
    saldos = obtener_cuentas_con_saldos()
        
    return render_template("cuentas/index.html", cuentas=cuentas,saldos=saldos)

@cuenta_bp.route("/cuentas/editar/<int:cuenta_id>", methods=["POST"])
def editar_nombre_cuenta(cuenta_id):
    
    nuevo_nombre = request.form.get("nombre")
    
    try:
        actualizada = editar_cuenta(cuenta_id,nuevo_nombre)
        
    except ValueError as error:
        flash(str(error), "error")
        return redirect(url_for("cuentas.cuenta"))
    else:
        if actualizada:
            flash("Nombre de la cuenta actualizado correctamente", "success")
        else:
            flash("No se pudo actualizar el nombre de la cuenta", "error")
            
    return redirect(url_for("cuentas.cuenta"))

@cuenta_bp.route("/cuentas/eliminar/<int:cuenta_id>", methods=["POST"])

def eliminar_cuenta_cuenta(cuenta_id):
    
    try:
        eliminada = eliminar_cuenta_service(cuenta_id)
    except ValueError as error:
        flash(str(error), "error")
        return redirect(url_for("cuentas.cuenta"))
    else:
        if eliminada:
            flash("Cuenta eliminada correctamente", "success")
        else:
            flash("No se pudo eliminar la cuenta", "error")
    
    return redirect(url_for("cuentas.cuenta"))