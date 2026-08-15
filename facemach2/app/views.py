from flask import Blueprint, render_template, request, redirect, url_for
from .models import db, User

import random


main = Blueprint("main", __name__)


@main.route("/")
def batalha():

    pessoas = User.query.all()

    if len(pessoas) < 2:
        return "É necessário ter pelo menos 2 pessoas cadastradas."

    pessoa1, pessoa2 = random.sample(pessoas, 2)

    return render_template(
        "batalha.html",
        pessoa1=pessoa1,
        pessoa2=pessoa2
    )


@main.route("/votar", methods=["POST"])
def votar():

    vencedor_id = request.form["vencedor"]
    perdedor_id = request.form["perdedor"]

    vencedor = db.session.get(User, vencedor_id)
    perdedor = db.session.get(User, perdedor_id)

    if vencedor is None or perdedor is None:
        return "Pessoa não encontrada.", 404

    vencedor.rating += 100
    perdedor.rating -= 100

    db.session.commit()

    return redirect(url_for("main.batalha"))


@main.route("/ranking")
def ranking():

    pessoas = User.query.order_by(
        User.rating.desc()
    ).all()

    return render_template(
        "ranking.html",
        pessoas=pessoas
    )