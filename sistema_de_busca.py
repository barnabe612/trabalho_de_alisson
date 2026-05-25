def busca_item():
    print("=== SISTEMA DE BUSCA DE LIVROS ===")

    livros = []

    # 📂 Carregar livros
    try:
        with open("catalogo_de_livros.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                partes = linha.split("; ")

                # Evita erro se linha estiver incompleta
                if len(partes) < 6:
                    continue

                livro = {
                    "nome": partes[0],
                    "autor": partes[1],
                    "ano": partes[2],
                    "genero": partes[3],
                    "sinopse": partes[4],
                    "preco": partes[5]
                }

                livros.append(livro)

    except FileNotFoundError:
        print("Arquivo 'catalogo_de_livros.txt' não encontrado.")
        return

    # 🔁 Menu de busca
    while True:
        print("\nBuscar por:")
        print("1 - Nome")
        print("2 - Autor")
        print("3 - Gênero")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "0":
            print("Saindo...")
            break

        if opcao not in ["1", "2", "3"]:
            print("Opção inválida.")
            continue

        busca = input("Digite sua busca: ").strip().lower()
        resultados = []

        # 🔎 Buscar livros
        for livro in livros:
            if (
                (opcao == "1" and busca in livro["nome"].lower()) or
                (opcao == "2" and busca in livro["autor"].lower()) or
                (opcao == "3" and busca in livro["genero"].lower())
            ):
                resultados.append(livro)

        # 📚 Mostrar resultados
        if resultados:
            print("\n📚 Resultados encontrados:\n")

            for i, livro in enumerate(resultados):
                print(f"{i + 1} - {livro['nome']} | {livro['autor']}")

            while True:
                escolha = input("\nDigite o número do livro para ver detalhes (ou 0 para voltar): ")

                if escolha == "0":
                    break

                if escolha.isdigit():
                    escolha = int(escolha)

                    if 1 <= escolha <= len(resultados):
                        livro = resultados[escolha - 1]

                        print("\n📖 DETALHES DO LIVRO")
                        print(f"Nome: {livro['nome']}")
                        print(f"Autor: {livro['autor']}")
                        print(f"Ano: {livro['ano']}")
                        print(f"Gênero: {livro['genero']}")
                        print(f"Sinopse: {livro['sinopse']}")
                        print(f"Preço: R$ {livro['preco']}")

                    #parte de leticia
                    while True:
                        carrinho = input("\nDeseja adicionar este livro ao carrinho? (S/N): ").strip().lower()

                        if carrinho == "s":
                            try:
                                with open("carrinho.txt", "a", encoding="utf-8") as carfiles:
                                    linha = f"{livro['nome']};{livro['preco']}\n"
                                    carfiles.write(linha)

                                print("✅ Livro adicionado ao carrinho!")

                                # 🔎 DEBUG (confirma que salvou)
                                print("Salvo:", linha)

                            except Exception as erro:
                                print("❌ Erro ao salvar:", erro)

                            break

                        elif carrinho == "n":
                            print("❌ Livro não adicionado.")
                            break

                        else:
                            print("Digite apenas S ou N.")
                        break
                else:
                    print("Digite um número válido.")
        else:
            print("\nNenhum livro encontrado.")