def login():
    import main as main
    print("===== LOGIN =====")

    email = input("Digite seu email: ")
    senha = input("Digite sua senha: ")

    try:
        with open("cadastros.txt", "r") as arquivo:
            usuarios = arquivo.readlines()
    except FileNotFoundError:
        print("Nenhum usuário cadastrado ainda.\n")
        return

    login_valido = False

    for linha in usuarios:
        dados = linha.strip().split(";")


        if len(dados) != 3:
            continue

        nome_arquivo, senha_arquivo, email_arquivo = dados

        if email == email_arquivo and senha == senha_arquivo:
            print(f"\nLogin realizado com sucesso! Bem-vindo, {nome_arquivo}\n")
            login_valido = True
            break

    if not login_valido:
        print("\nEmail ou senha incorretos!\n")