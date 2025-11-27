def menu_admin(enviar):
    while True:
        print("\nPainel Administrador")
        print("1. Adicionar Medicamento")
        print("2. Atualizar Medicamento")
        print("3. Remover Medicamento")
        print("4. Listar Medicamentos")
        print("5. Todas as Vendas")
        print("0. Sair")
        op = input("Opção: ")
        if op == "1":
            nome = input("Nome: ")
            preco = input("Preço: ")
            quant = input("Quantidade: ")
            val = input("Validade: ")
            print(enviar(f"ADDMED:{nome}:{preco}:{quant}:{val}"))
        elif op == "2":
            id_med = input("ID: ")
            preco = input("Novo preço: ")
            quant = input("Nova quantidade: ")
            val = input("Nova validade: ")
            print(enviar(f"ATUMED:{id_med}:{preco}:{quant}:{val}"))
        elif op == "3":
            id_med = input("ID: ")
            print(enviar(f"REMMED:{id_med}"))
        elif op == "4":
            print(enviar("LISTAMED:"))
        elif op == "5":
            print(enviar("TODASVENDAS:"))
        elif op == "0":
            break
