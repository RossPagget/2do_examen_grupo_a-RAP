from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.bp_medicos.models import Medico

bp_medicos = Blueprint("medicos", __name__, template_folder="templates")


@bp_medicos.route("/")
def listar():
    medicos = Medico.query.all()
    return render_template("bp_medicos/index.html", medicos=medicos)


@bp_medicos.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        nombre       = request.form.get("nombre", "").strip()
        especialidad = request.form.get("especialidad", "").strip()
        if not nombre or not especialidad:
            flash("Todos los campos son obligatorios.", "error")
            return render_template("bp_medicos/nuevo.html")
        db.session.add(Medico(nombre=nombre, especialidad=especialidad))
        db.session.commit()
        flash("Médico registrado correctamente.")
        return redirect(url_for("medicos.listar"))
    return render_template("bp_medicos/nuevo.html")


@bp_medicos.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    medico = Medico.query.get_or_404(id)
    if request.method == "POST":
        medico.nombre       = request.form.get("nombre", "").strip()
        medico.especialidad = request.form.get("especialidad", "").strip()
        if not medico.nombre or not medico.especialidad:
            flash("Todos los campos son obligatorios.", "error")
            return render_template("bp_medicos/editar.html", medico=medico)
        db.session.commit()
        flash("Médico actualizado.")
        return redirect(url_for("medicos.listar"))
    return render_template("bp_medicos/editar.html", medico=medico)


@bp_medicos.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    medico = Medico.query.get_or_404(id)
    db.session.delete(medico)
    db.session.commit()
    flash("Médico eliminado.")
    return redirect(url_for("medicos.listar"))
