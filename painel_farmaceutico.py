def menu_farmaceutico(enviar, id_user):
    while True:
        print("\nPainel Farmacêutico")
        print("1. Listar Medicamentos")
        print("2. Registar Venda")
        print("3. Histórico das minhas vendas")
        print("0. Sair")
        op = input("Opção: ")
        if op == "1":
            print(enviar("LISTAMED:"))
        elif op == "2":
            id_med = input("ID Medicamento: ")
            quant = input("Quantidade: ")
            print(enviar(f"VENDER:{id_user}:{id_med}:{quant}"))
        elif op == "3":
            print(enviar(f"HISTVENDAS:{id_user}"))
        elif op == "0":
            break
