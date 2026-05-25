import login_e_cadastro as cadastro_e_l #importando os negócios e dando "apelido"
import cadastro_projeto as cadastro_p
import catalogo as catalogo_p
import sistema_de_busca as sistema_b
import catalogo as catalog
import sistema_de_busca as sist_busc
import carrinho as little_car

#Projeto de Alisson
#Equipe: Givanilson, Emanuelly, Mariana, Victor Hugo, Kauã e Leticia.
#Tema: Site de livros

input("\nIniciar sistema?\n")
option = -1 #loop infinito enquanto o ser humano não clica em 0
while option != 0:
      print(f"\n\033[38;5;153m{'==='*2} LOJA AVAIARAS {'==='*2}\n")
      print('''
      ❓ O que você busca?\n
      1. Logar
      2. Cadastrar
      3. Catalogar
      4. Buscar livros
      5. Ver carrinho
      0. Sair
      ''')
      option = int(input("\033[38;5;153m🔢 Digite o número da operação desejada:\033 \n"))#opção
           
      if option == 1:# a depender da opção escolhida ele manda opção que a pessoa escolheu
            cadastro_e_l.login()
      elif option == 2:
            cadastro_p.cadastro()
      elif option == 3:
            catalog.catalogo_livros()
      elif option == 4:
            sist_busc.busca_item()
      elif option == 5:
            little_car.carrin_menu()
      elif option == 0:
            break #cabo
      else:
            print('''Num vai dar... :(
            Digite uma opção válida meu mano pfv.
                  ''')