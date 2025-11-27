def menu_cliente(enviar, id_user):
    while True:
        print("\nPainel Cliente")
        print("1. Listar Medicamentos")
        print("2. Comprar Medicamento")
        print("3. Histórico de Compras")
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
