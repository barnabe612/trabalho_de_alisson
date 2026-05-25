def catalogo_livros():
    print("\n", "---"*2, "CATALOGAR LIVROS", "---"*2)
    opcao = ""
    while opcao != "n":
        nome = input("\nNome do livro:\n")
        autor = input("\nAutor do livro:\n")
        while True:
            try:
                ano = int(input("\nAno em que foi escrito:\n"))
            except ValueError:
                print("\nDigitou errado tente novamente!")
            finally:
                break
        print('''\nQual o gênero?
              
        1. Romance
        2. Biografia
        3. Aventura
        4. Filosofia
        5. Teologia\n''')
        while True:
            try:
                nmrgnr = int(input(""))
            except ValueError:
                print("\nVocê digitou um valor inválido, tente novamente!")
            finally:
                break
        if (nmrgnr == 1):
            genero = "Romance"
        elif (nmrgnr == 2):
            genero = "Biografia"  
        elif (nmrgnr == 3):
            genero = "Aventura"
        elif (nmrgnr == 4):
            genero = "Filosofia"  
        elif (nmrgnr == 5):
            genero = "Teologia" 

        sinopse = input("\nSinopse do livro:\n")

        while True:
            try:
                preco = float(input("\nPreço do livro:\n"))
            except ValueError:
                print("\nDigitou errado, tente novamente!")
            finally:
                break
        with open('catalogo_de_livros.txt', 'a', encoding='utf-8') as bookfiles:
            bookfiles.write("\n"+f'{nome};{autor};{ano};{genero};{sinopse};{preco}')
     
        print(f"\nO livro {nome} de {autor} foi catalogado com sucesso!\n")
     
        opcao = input("\nDeseja adicionar outro livro? (S/N)\n").lower()