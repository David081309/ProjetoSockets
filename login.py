from connect import obter_conexao

def login_utilizador(username, senha):
    conn = obter_conexao()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM utilizadores WHERE username=%s AND senha=%s",
        (username, senha)
    )
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user
