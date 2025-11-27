import socket
from login import login_utilizador
from registo import registar_utilizador
from painel_admin import menu_admin
from painel_farmaceutico import menu_farmaceutico
from painel_cliente import menu_cliente

def testar_servidor():
    try:
        with socket.socket() as s:
            s.settimeout(2)
            s.connect(('127.0.0.1', 6769))
            return True
    except Exception:
        return False

def enviar(msg):
    with socket.socket() as s:
        s.connect(('127.0.0.1', 6769))
        s.send(msg.encode())
        return s.recv(4096).decode()

while not testar_servidor():
    print("\nERRO: O servidor não está ligado!\nPor favor, inicia o servidor antes de usar o cliente.")
    input("Pressiona ENTER para tentar novamente.")

while True:
    print("\n1. Login")
    print("2. Registar")
    print("0. Sair")
    escolha = input("Opção: ")
    if escolha == "1":
        username = input("Username: ")
        senha = input("Senha: ")
        user = login_utilizador(username, senha)
        if user:
            tipo = user['tipo']
            id_user = user['id_utilizadores']
            print(f"[DEBUG] Tipo de utilizador encontrado na BD: {tipo}")
            if tipo == "admin":
                menu_admin(enviar)
            elif tipo == "farmaceutico":
                menu_farmaceutico(enviar, id_user)
            elif tipo == "cliente":
                menu_cliente(enviar, id_user)
            else:
                print("Tipo de utilizador não reconhecido na base de dados!")
        else:
            print("Login inválido.")
    elif escolha == "2":
        nome = input("Nome: ")
        username = input("Username: ")
        senha = input("Senha: ")
        tipo = input("Tipo (admin/farmaceutico/cliente): ")
        ok, msg = registar_utilizador(nome, username, senha, tipo)
        print(msg)
    elif escolha == "0":
        break
