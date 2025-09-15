estoque = {}

def adicionar_produto():
    nome = input("Nome do produto: ").strip()
    if nome in estoque:
        print("Produto já existe no estoque.")
        return
    try:
        preco = float(input("Preço do produto: "))
        quantidade = int(input("Quantidade disponível: "))
        estoque[nome] = {"nome": nome, "preco": preco, "quantidade": quantidade}
        print(f"Produto '{nome}' adicionado com sucesso.")
    except ValueError:
        print("Preço ou quantidade inválidos.")

def remover_produto():
    nome = input("Nome do produto a remover: ").strip()
    if nome in estoque:
        del estoque[nome]
        print(f"Produto '{nome}' removido do estoque.")
    else:
        print("Produto não encontrado.")

def listar_produtos():
    if not estoque:
        print("Estoque vazio.")
        return
    print("\nProdutos no estoque:")
    for produto in estoque.values():
        print(f"Nome: {produto['nome']}, Preço: R${produto['preco']:.2f}, Quantidade: {produto['quantidade']}")
    print()

def atualizar_produto():
    nome = input("Nome do produto a atualizar: ").strip()
    if nome not in estoque:
        print("Produto não encontrado.")
        return
    try:
        preco_input = input(f"Novo preço (atual R${estoque[nome]['preco']:.2f}, Enter para manter): ")
        quantidade_input = input(f"Nova quantidade (atual {estoque[nome]['quantidade']}, Enter para manter): ")
        if preco_input:
            estoque[nome]['preco'] = float(preco_input)
        if quantidade_input:
            estoque[nome]['quantidade'] = int(quantidade_input)
        print(f"Produto '{nome}' atualizado com sucesso.")
    except ValueError:
        print("Preço ou quantidade inválidos.")

while True:
    print("\n--- Sistema de Estoque ---")
    print("1 - Adicionar produto")
    print("2 - Remover produto")
    print("3 - Listar produtos")
    print("4 - Atualizar produto")
    print("5 - Sair")
    opcao = input("Escolha uma opção: ").strip()
    
    if opcao == "1":
        adicionar_produto()
    elif opcao == "2":
        remover_produto()
    elif opcao == "3":
        listar_produtos()
    elif opcao == "4":
        atualizar_produto()
    elif opcao == "5":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida.")
