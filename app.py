from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_bcrypt import Bcrypt
from database import init_db
from functools import wraps
from auth import cadastrar_usuario, autenticar_usuario

app = Flask(__name__)
app.secret_key = "chave_secreta_troque_isso"

bcrypt = Bcrypt(app)

# Inicializa o banco ao subir o servidor
with app.app_context():
    init_db()

# --- Decorator de proteção de rota ---
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "usuario_id" not in session:
            flash("Você precisa estar logado para acessar essa página.")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated

# --- Rotas ---

@app.route("/")
def index():
    return redirect(url_for("login"))

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        senha = request.form["senha"]

        sucesso, mensagem = cadastrar_usuario(nome, email, senha)
        flash(mensagem)

        if sucesso:
            return redirect(url_for("login"))
        
    return render_template("cadastro.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        senha = request.form["senha"]

        sucesso, usuario = autenticar_usuario(email, senha)

        if sucesso:
            session["usuario_id"] = usuario["id"]
            session["usuario_nome"] = usuario["nome"]
            return redirect(url_for("dashboard"))
        else:
            flash("Email ou senha incorretos.")

    return render_template("login.html")

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", nome=session["usuario_nome"])

@app.route("/logout")
def logout():
    session.clear()
    flash("Você saiu da conta.")
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)           