import socket
from connect import obter_conexao

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("0.0.0.0", 6769))
server_socket.listen()
print("Servidor a escutar...")

while True:
    conn, addr = server_socket.accept()
    cursor = None
    db_conn = None
    try:
        data = conn.recv(1024).decode().strip()
        db_conn = obter_conexao()
        cursor = db_conn.cursor(dictionary=True)
        
        if not data:
            conn.send(b"NENHUM_COMANDO_RECEBIDO")
        
        elif data.startswith("LOGIN:"):
            _, username, senha = data.split(":")
            cursor.execute("SELECT * FROM utilizadores WHERE username=%s AND senha=%s", (username, senha))
            user = cursor.fetchone()
            # Usa o nome correto da chave primária
            if user:
                resposta = f"LOGIN_OK:{user['tipo']}:{user['id_utilizadores']}"
                conn.send(resposta.encode())
            else:
                conn.send(b"LOGIN_FAIL")
        
        elif data.startswith("REGISTAR:"):
            _, nome, username, senha, tipo = data.split(":")
            tipos_validos = ["admin", "farmaceutico", "cliente"]
            if tipo not in tipos_validos:
                conn.send(b"TIPO_INVALIDO")
            else:
                cursor.execute("INSERT INTO utilizadores (nome, username, senha, tipo) VALUES (%s,%s,%s,%s)",
                       (nome, username, senha, tipo))
                db_conn.commit()
                conn.send(b"REGISTO_OK")

        
        elif data.startswith("ADDMED:"):
            _, nome, preco, quantidade, validade = data.split(":")
            cursor.execute("INSERT INTO medicamentos (nome, preco, quantidade, validade) VALUES (%s,%s,%s,%s)",
                           (nome, float(preco), int(quantidade), validade))
            db_conn.commit()
            conn.send(b"MEDICAMENTO_ADICIONADO")
        
        elif data.startswith("ATUMED:"):
            _, id_med, preco, quantidade, validade = data.split(":")
            cursor.execute("UPDATE medicamentos SET preco=%s, quantidade=%s, validade=%s, ativo=TRUE WHERE id_medicamentos=%s",
               (float(preco), int(quantidade), validade, int(id_med)))
            db_conn.commit()
            conn.send(b"MED_ATUALIZADO")
        
        elif data.startswith("REMMED:"):
            _, id_med = data.split(":")
            cursor.execute("UPDATE medicamentos SET ativo=FALSE WHERE id_medicamentos=%s", (int(id_med),))
            db_conn.commit()
            conn.send(b"MED_REMOVIDO")
        
        elif data.startswith("LISTAMED:"):
            cursor.execute("SELECT * FROM medicamentos WHERE ativo=TRUE")
            meds = cursor.fetchall()
            conn.send(str(meds).encode())
        
        elif data.startswith("VENDER:"):
            _, id_user, id_med, quantidade = data.split(":")
            cursor.execute("SELECT preco, quantidade FROM medicamentos WHERE id_medicamentos=%s AND ativo=TRUE", (int(id_med),))
            med = cursor.fetchone()
            if not med or med["quantidade"] < int(quantidade):
                conn.send(b"STOCK_INSUFICIENTE")
            else:
                cursor.execute("UPDATE medicamentos SET quantidade=quantidade-%s WHERE id_medicamentos=%s",
                               (int(quantidade), int(id_med)))
                cursor.execute("INSERT INTO vendas (id_utilizadores, id_medicamentos, quantidade, total, data) VALUES (%s,%s,%s,%s,NOW())",
                               (int(id_user), int(id_med), int(quantidade), float(med["preco"]) * int(quantidade)))
                db_conn.commit()
                conn.send(b"COMPRA_CONFIRMADA")
        
        elif data.startswith("HISTVENDAS:"):
            _, id_user = data.split(":")
            cursor.execute("SELECT v.*, m.nome FROM vendas v JOIN medicamentos m ON v.id_medicamentos=m.id_medicamentos WHERE v.id_utilizadores=%s", (int(id_user),))
            vendas = cursor.fetchall()
            conn.send(str(vendas).encode())
        
        elif data.startswith("TODASVENDAS:"):
            cursor.execute("SELECT v.*, m.nome, u.nome as cliente FROM vendas v JOIN medicamentos m ON v.id_medicamentos=m.id_medicamentos JOIN utilizadores u ON v.id_utilizadores=u.id_utilizadores")
            vendas = cursor.fetchall()
            conn.send(str(vendas).encode())
        
        else:
            conn.send(b"COMANDO_INVALIDO")
    except Exception as e:
        conn.send(f"ERRO:{str(e)}".encode())
    finally:
        if cursor is not None:
            cursor.close()
        if db_conn is not None:
            db_conn.close()
        conn.close()
