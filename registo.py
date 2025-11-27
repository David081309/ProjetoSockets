from connect import obter_conexao

def registar_utilizador(nome, username, senha, tipo):
    tipos_validos = ["admin", "farmaceutico", "cliente"]
    if tipo not in tipos_validos:
        return False, "TIPO_INVALIDO"
    conn = obter_conexao()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO utilizadores (nome, username, senha, tipo) VALUES (%s, %s, %s, %s)",
        (nome, username, senha, tipo)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return True, "REGISTO_OK"
