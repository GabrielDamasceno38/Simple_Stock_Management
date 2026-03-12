# Sistema simples de controle de estoque
# Disciplina: Engenharia de Software
# Objetivo:
# Controlar entrada e saída de produtos no estoque,
# registrando quantidade, data e responsável pela movimentação.

from datetime import datetime

# Dicionário com produtos já cadastrados no sistema
estoque = {
    "Caneta": 100,
    "Caderno": 50,
    "Borracha": 80,
    "Lápis": 120
}

# Lista para armazenar o histórico das movimentações
movimentacoes = []

def exibir_produtos():
    """Exibe todos os produtos cadastrados e suas quantidades."""
    print("\n=== PRODUTOS EM ESTOQUE ===")
    for produto, quantidade in estoque.items():
        print(f"Produto: {produto} | Quantidade: {quantidade}")

def registrar_entrada():
    """Registra a entrada de produtos no estoque."""
    print("\n=== REGISTRO DE ENTRADA DE PRODUTO ===")
    produto = input("Informe o nome do produto: ").strip()

    # Verifica se o produto já está cadastrado
    if produto not in estoque:
        print("Erro: produto não cadastrado no sistema.")
        return

    try:
        quantidade = int(input("Informe a quantidade recebida: "))
        if quantidade <= 0:
            print("Erro: a quantidade deve ser maior que zero.")
            return
    except ValueError:
        print("Erro: digite um número inteiro válido para a quantidade.")
        return

    data_entrada = input("Informe a data da entrada (dd/mm/aaaa) ou pressione ENTER para usar a data atual: ").strip()
    if data_entrada == "":
        data_entrada = datetime.now().strftime("%d/%m/%Y")

    # Atualiza o estoque automaticamente
    estoque[produto] += quantidade

    # Registra a movimentação
    movimentacoes.append({
        "tipo": "Entrada",
        "produto": produto,
        "quantidade": quantidade,
        "data": data_entrada,
        "responsavel": "Fornecedor/Compra"
    })

    print(f"Entrada registrada com sucesso. Novo estoque de {produto}: {estoque[produto]}")

def registrar_saida():
    """Registra a saída de produtos do estoque."""
    print("\n=== REGISTRO DE SAÍDA DE PRODUTO ===")
    produto = input("Informe o nome do produto: ").strip()

    # Verifica se o produto já está cadastrado
    if produto not in estoque:
        print("Erro: produto não cadastrado no sistema.")
        return

    try:
        quantidade = int(input("Informe a quantidade retirada: "))
        if quantidade <= 0:
            print("Erro: a quantidade deve ser maior que zero.")
            return
    except ValueError:
        print("Erro: digite um número inteiro válido para a quantidade.")
        return

    # Valida se há estoque suficiente
    if quantidade > estoque[produto]:
        print("Erro: quantidade insuficiente em estoque para realizar a saída.")
        return

    data_saida = input("Informe a data da saída (dd/mm/aaaa) ou pressione ENTER para usar a data atual: ").strip()
    if data_saida == "":
        data_saida = datetime.now().strftime("%d/%m/%Y")

    responsavel = input("Informe o nome do responsável pela retirada: ").strip()
    if responsavel == "":
        print("Erro: é necessário informar o responsável pela retirada.")
        return

    # Atualiza o estoque
    estoque[produto] -= quantidade

    # Registra a movimentação
    movimentacoes.append({
        "tipo": "Saída",
        "produto": produto,
        "quantidade": quantidade,
        "data": data_saida,
        "responsavel": responsavel
    })

    print(f"Saída registrada com sucesso. Novo estoque de {produto}: {estoque[produto]}")

def exibir_movimentacoes():
    """Exibe o histórico de entradas e saídas."""
    print("\n=== HISTÓRICO DE MOVIMENTAÇÕES ===")
    if len(movimentacoes) == 0:
        print("Nenhuma movimentação registrada.")
    else:
        for mov in movimentacoes:
            print(
                f"Tipo: {mov['tipo']} | "
                f"Produto: {mov['produto']} | "
                f"Quantidade: {mov['quantidade']} | "
                f"Data: {mov['data']} | "
                f"Responsável: {mov['responsavel']}"
            )

def menu():
    """Menu principal do sistema."""
    while True:
        print("\n========== MENU ==========")
        print("1 - Exibir produtos em estoque")
        print("2 - Registrar entrada de produto")
        print("3 - Registrar saída de produto")
        print("4 - Exibir histórico de movimentações")
        print("5 - Encerrar sistema")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            exibir_produtos()
        elif opcao == "2":
            registrar_entrada()
        elif opcao == "3":
            registrar_saida()
        elif opcao == "4":
            exibir_movimentacoes()
        elif opcao == "5":
            print("Sistema encerrado com sucesso.")
            break
        else:
            print("Opção inválida. Tente novamente.")

# Execução do programa
menu()