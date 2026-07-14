from flask import Flask, render_template, request
import mysql.connector
import os

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

if load_dotenv:
    load_dotenv()

mb = mysql.connector.connect(
    host=os.environ.get("DB_HOST", "localhost"),
    user=os.environ.get("DB_USER", "root"),
    password=os.environ.get("DB_PASSWORD", ""),
    database=os.environ.get("DB_NAME", "login")
)
mc = mb.cursor(dictionary=True)

app = Flask(__name__)
app.secret_key = os.urandom(24)


def listar_clientes():
    sql = """SELECT c.dni_cli, c.nom_cli, c.ape_cli, c.tel_cli, p.nom_prov 
             FROM clientes as c
             INNER JOIN provincias as p ON c.id_prov = p.id_prov
             ORDER BY c.nom_cli ASC"""
    mc.execute(sql)
    return mc.fetchall()


def listar_provincias():
    sql = "SELECT * FROM provincias ORDER BY nom_prov ASC"
    mc.execute(sql)
    return mc.fetchall()


@app.route("/")
def index():
    return inicio()


@app.route("/inicio")
def inicio():
    return render_template("index.html")


@app.route("/alta_provincias")
def alta_provincias():
    return render_template("alta_provincias.html")

@app.route("/grabar_provincia", methods=["POST"])
def grabar_provincia():
    prov = request.form["provincia"]
    sql = "SELECT * FROM provincias WHERE nom_prov = %s"
    mc.execute(sql, (prov,))
    existe = mc.fetchall()

    if existe:
        return render_template("alta_provincias.html", mensaje=f"La provincia {prov} ya existe",tipo="alert-danger")
    else:
        sql = "INSERT INTO provincias (nom_prov) VALUES (%s)"
        mc.execute(sql, (prov,))
        mb.commit()
        return render_template("alta_provincias.html", mensaje=f"{prov} grabada correctamente", tipo="alert-success")


@app.route("/alta_clientes")
def alta_clientes():
    provincias = listar_provincias()
    return render_template("alta_clientes.html", provincias=provincias)


@app.route("/grabar_cliente", methods=["POST"])
def grabar_cliente():
    dni = request.form["dni"]
    nom = request.form["nombre"]
    ape = request.form["apellidos"]
    tel = request.form["telefono"]
    prov = request.form["provincia"]
    sql = "SELECT * FROM clientes WHERE dni_cli = %s"
    mc.execute(sql, (dni,))
    existe = mc.fetchall()
    provincias = listar_provincias()

    if existe:
        return render_template("alta_clientes.html", provincias=provincias, mensaje=f"El DNI {dni} ya existe", tipo="alert-danger")
    else:
        sql = """INSERT INTO clientes 
                 (dni_cli, nom_cli, ape_cli, tel_cli, id_prov)
                 VALUES (%s, %s, %s, %s, %s)"""
        mc.execute(sql, (dni, nom, ape, tel, prov))
        mb.commit()
        provincias = listar_provincias()

        return render_template("alta_clientes.html", provincias=provincias, mensaje=f"{nom} {ape} grabado correctamente",tipo="alert-success")


@app.route("/consulta_clientes")
def consulta_clientes():
    datos = listar_clientes()
    return render_template("consulta_clientes.html", clientes=datos)


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
