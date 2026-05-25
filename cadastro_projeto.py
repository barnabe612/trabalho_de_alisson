def cadastro(): 

    print("Digite seu nome:")
    nome = input()

    print("Digite a sua senha:")
    senha = input()
    
    print("Confirme a sua senha:")
    conf = input()

    while senha == "" or len(senha) < 7 or conf != senha:
        conf = ""
        print("Senha inválida! Digite novamente: ")
        senha = input()
        print("Confirme a sua senha:")
        conf = input()
    
    print("Digite o seu email:")
    gmail = input()

    print(f"{nome};{senha};{gmail}\n") 

    with open("cadastros.txt", "a") as arquivo:
        arquivo.write(f"{nome};{senha};{gmail}\n") 

    print(f"Cadastro salvo com sucesso!, {nome}") 