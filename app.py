from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)


def carregar_clientes():
    with open("clientes.json", "r") as f:
        return json.load(f)


def salvar_clientes(clientes):
    with open("clientes.json", "w") as f:
        json.dump(clientes, f, indent=4)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/clientes")
def clientes():
    dados = carregar_clientes()
    return render_template("clientes.html", clientes=dados)


@app.route("/cadastrar_cliente", methods=["GET", "POST"])
def cadastrar_cliente():

    if request.method == "POST":

        nome = request.form["nome"]

        clientes = carregar_clientes()

        if nome not in clientes:
            clientes[nome] = []

        salvar_clientes(clientes)

        return redirect("/clientes")

    return render_template("cadastrar_cliente.html")


@app.route("/deletar_cliente/<cliente>")
def deletar_cliente(cliente):

    clientes = carregar_clientes()

    if cliente in clientes:
        del clientes[cliente]

    salvar_clientes(clientes)

    return redirect("/clientes")


@app.route("/adicionar_servico/<cliente>", methods=["GET","POST"])
def adicionar_servico(cliente):

    if request.method == "POST":

        servico = request.form["servico"]
        preco = request.form["preco"]
        status = request.form["status"]
        descricao = request.form["descricao"]

        clientes = carregar_clientes()

        clientes[cliente].append({

            "servico": servico,
            "preco": preco,
            "status": status,
            "descricao": descricao

        })

        salvar_clientes(clientes)

        return redirect("/clientes")

    return render_template("adicionar_servico.html", cliente=cliente)


@app.route("/editar_servico/<cliente>/<int:indice>", methods=["GET","POST"])
def editar_servico(cliente, indice):

    clientes = carregar_clientes()

    if request.method == "POST":

        clientes[cliente][indice]["servico"] = request.form["servico"]
        clientes[cliente][indice]["preco"] = request.form["preco"]
        clientes[cliente][indice]["status"] = request.form["status"]
        clientes[cliente][indice]["descricao"] = request.form["descricao"]

        salvar_clientes(clientes)

        return redirect("/clientes")

    servico = clientes[cliente][indice]

    return render_template(
        "editar_servico.html",
        cliente=cliente,
        servico=servico
    )


app.run(debug=True)