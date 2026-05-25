def carrin_menu(): #primeiro criei a funçao carrinho que  é responsavel por todo sistema 
    try:
        with open("carrinho.txt", "r", encoding="utf-8") as carrinho: #ler o arquivo e salvar as linhas 
            linhas = carrinho.readlines()
    except FileNotFoundError: #se não ouver nada escrito ele define a variavel vazia
        linhas = []

    if not linhas: #se a variavel estiver vazia ele printa carrinho vazio
        print("Carrinho vazio.")
        return

    print("\nCARRINHO:") #inicio do sistema
    total = 0 #define o total como zero

    for i, linha in enumerate(linhas): #enumera as linhas
        titulo, preco = linha.strip().split(";") #separa o titulo e preço pelo ":"
        preco = float(preco) #define preço como float, para poder somar
        
        print(f"{i+1} - {titulo} | R$ {preco:.2f}") #mostra os itens
        total += preco #soma todos os preços e adiciona-os ao total

    print(f"Total: R$ {total:.2f}") #printa o total
    
    while True: 
        print("\n1 - Remover item")
        print("2 - Finalizar compra")
        print("0 - Voltar")

        opcao = input("Escolha: ") #pede pra o usuário escolher

        if opcao == "1": #se o carrinho estiver vazio
            if not linhas:
                print("Carrinho vazio.")
                continue

            try: #se não ele escolhe um livro da lista
                num = int(input("Digite o número do livro para remover: ")) - 1

                if 0 <= num < len(linhas): #escolher um dos itens da lista
                    del linhas[num]

                    with open("carrinho.txt", "w", encoding="utf-8") as f: #escreve por cima do livro selecionado e o apaga
                        f.writelines(linhas)

                    print("Livro removido com sucesso!")
                else: #se não escolher um livro da lista
                    print("Número inválido.")

            except ValueError: #nãoi digitar um número
                print("Digite um número válido.")

        elif opcao == "2": #se comprar
            with open("carrinho.txt", "w", encoding="utf-8") as f:
                pass  # limpa o arquivo

            print("Compra finalizada!") #acaba a compra :)
            break

        elif opcao == "0":  #sai do carrinho
            break

        else: #digitar uma função inexistente
            print("Opção inválida.")