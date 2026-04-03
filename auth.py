from database import get_connection
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()

def cadastrar_usuario(nome, email, senha):
    conn = get_connection()
    cursor = conn.cursor()

    # Verificar se o email ja existe
    cursor.execute("SELECT id FROM usuarios WHERE email = ?", (email,))
    if cursor.fetchone():
        conn.close()
        return False, "Email já cadastrado."
    
    # Criptografa a senha antes de salvar
    senha_hash = bcrypt.generate_password_hash(senha).decode("utf-8")

    cursor.execute(
        "INSERT INTO usuarios (nome, email, senha) VALUES (?,?,?)",
        (nome, email, senha_hash)
    )
    conn.commit()
    conn.close()
    return True, "Cadastro realizado com sucesso!"

def autenticar_usuario(email, senha):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE email = ?", (email,))
    usuario = cursor.fetchone()
    conn.close()

    if not usuario:
        return False, None
    
    # Compara a senha digitada com o hash salvo no banco
    if bcrypt.check_password_hash(usuario["senha"], senha):
        return True, dict(usuario)
    
    return False, None