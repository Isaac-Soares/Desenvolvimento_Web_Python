from flask import render_template
from . import bp


@bp.route("/avisos")   
def avisos():
    avisos = []
    return render_template("notices/avisos.html", avisos=avisos)