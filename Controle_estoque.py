# Projeto 11 — Controle de Estoque

estoque = {}  # Dicionário para armazenar os produtos

while True:
    print("\n===== SISTEMA DE CONTROLE DE ESTOQUE =====")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Atualizar estoque (entrada/saída)")
    print("4 - Remover produto")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    # --- Cadastro de produto ---
    if opcao == "1":
        nome = input("Nome do produto: ").strip().lower()
        if nome in estoque:
            print("⚠️ Produto já cadastrado!")
        else:
            try:
                quantidade = int(input("Quantidade inicial: "))
                preco = float(input("Preço unitário (R$): "))
                estoque[nome] = {"quantidade": quantidade, "preco": preco}
                print(f"✅ Produto '{nome}' cadastrado com sucesso!")
            except ValueError:
                print("⚠️ Quantidade e preço devem ser números válidos.")

    # --- Listar produtos ---
    elif opcao == "2":
        if len(estoque) == 0:
            print("📦 Nenhum produto cadastrado.")
        else:
            print("\n📋 LISTA DE PRODUTOS:")
            print("-" * 40)
            for nome, dados in estoque.items():
                print(f"Produto: {nome.capitalize()}")
                print(f"Quantidade: {dados['quantidade']}")
                print(f"Preço: R$ {dados['preco']:.2f}")
                print("-" * 40)

    # --- Atualizar estoque ---
    elif opcao == "3":
        if len(estoque) == 0:
            print("📦 Nenhum produto para atualizar.")
        else:
            nome = input("Nome do produto: ").strip().lower()
            if nome not in estoque:
                print("❌ Produto não encontrado.")
            else:
                print("1 - Entrada de estoque")
                print("2 - Saída de estoque")
                tipo = input("Escolha o tipo de movimentação: ")

                try:
                    qtd = int(input("Quantidade: "))
                    if qtd <= 0:
                        print("⚠️ Quantidade deve ser positiva.")
                        continue

                    if tipo == "1":
                        estoque[nome]["quantidade"] += qtd
                        print(f"📈 Adicionadas {qtd} unidades ao produto '{nome}'.")
                    elif tipo == "2":
                        if qtd > estoque[nome]["quantidade"]:
                            print("⚠️ Estoque insuficiente!")
                        else:
                            estoque[nome]["quantidade"] -= qtd
                            print(f"📉 Removidas {qtd} unidades do produto '{nome}'.")
                    else:
                        print("⚠️ Tipo inválido.")
                except ValueError:
                    print("⚠️ Digite um número válido.")

    # --- Remover produto ---
    elif opcao == "4":
        if len(estoque) == 0:
            print("📦 Nenhum produto para remover.")
        else:
            nome = input("Nome do produto a remover: ").strip().lower()
            if nome in estoque:
                del estoque[nome]
                print(f"🗑️ Produto '{nome}' removido com sucesso.")
            else:
                print("❌ Produto não encontrado.")

    # --- Sair do sistema ---
    elif opcao == "5":
        print("👋 Encerrando o sistema de estoque. Até logo!")
        break

    else:
        print("⚠️ Opção inválida. Tente novamente.")
