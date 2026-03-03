from flask import render_template
from . import bp

@bp.route("/missoes")
def missions():
    missions = ["libera","code","comprar lanche"]
    return render_template("missions/missoes.html", missions = missions)