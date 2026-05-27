from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.bp_pacientes.models import Paciente

bp_pacientes = Blueprint("pacientes", __name__, template_folder="templates")


@bp_pacientes.route("/")
def listar():
    pacientes = Paciente.query.all()
    return render_template("bp_pacientes/index.html", pacientes=pacientes)


@bp_pacientes.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        nombre   = request.form.get("nombre", "").strip()
        telefono = request.form.get("telefono", "").strip()
        if not nombre:
            flash("El nombre es obligatorio.", "error")
            return render_template("bp_pacientes/nuevo.html")
        db.session.add(Paciente(nombre=nombre, telefono=telefono))
        db.session.commit()
        flash("Paciente registrado correctamente.")
        return redirect(url_for("pacientes.listar"))
    return render_template("bp_pacientes/nuevo.html")


@bp_pacientes.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    paciente = Paciente.query.get_or_404(id)
    if request.method == "POST":
        paciente.nombre   = request.form.get("nombre", "").strip()
        paciente.telefono = request.form.get("telefono", "").strip()
        if not paciente.nombre:
            flash("El nombre es obligatorio.", "error")
            return render_template("bp_pacientes/editar.html", paciente=paciente)
        db.session.commit()
        flash("Paciente actualizado.")
        return redirect(url_for("pacientes.listar"))
    return render_template("bp_pacientes/editar.html", paciente=paciente)


@bp_pacientes.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    paciente = Paciente.query.get_or_404(id)
    db.session.delete(paciente)
    db.session.commit()
    flash("Paciente eliminado.")
    return redirect(url_for("pacientes.listar"))
