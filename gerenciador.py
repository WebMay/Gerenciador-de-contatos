def adicionando_contatos(contatos, nome, telefone, email):
    contato = {"Nome": nome, "Telefone": telefone, "Email": email, "Favoritada": False}
    contatos.append(contato)
    print(f"Nome:{nome}, adicionado com sucesso.")
    print(f"Telefone:{telefone}, adicionado com sucesso.")
    print(f"Email:{email}, adicionado com sucesso.")
    return

def visualizcao_contatos(contatos):
    print("\nLista de contatos:")
    for indice, contato in enumerate(contatos, start=1):
        lista_nome = contato["Nome"]
        lista_telefone = contato["Telefone"]
        lista_email = contato["Email"]
        print(f"Indice: {indice}")
        print(f"Nome: {lista_nome}")
        print(f"Telefone: {lista_telefone}")
        print(f"Email: {lista_email}")

    return 

def editando_contato(contatos, indice_contato, novo_nome, novo_telefone, novo_email):
    lista_contato = int(indice_contato) - 1

    if lista_contato >= 0 and lista_contato < len(contatos):
        contatos[lista_contato]["Nome"] = novo_nome
        contatos[lista_contato]["Telefone"] = novo_telefone
        contatos[lista_contato]["Email"] = novo_email
        print(f"Nome:{novo_nome} atualizado com sucesso")
        print(f"Telefone:{novo_telefone} atualizado com sucesso")
        print(f"Email:{novo_email} atualizado com sucesso")
    else:
        print("Indice inválido")

    return 

def marcar_favorito(contatos, lista_contato):
     contato_marcado = int(lista_contato) - 1

     contatos[contato_marcado]["Favoritada"] = True
     print(f"Contato: {lista_contato} favoritado com sucesso.")
    
     return 

def desmarcar_favorito(contatos, lista_contato):
     contato_desmarcado = int(lista_contato) - 1

     contatos[contato_desmarcado]["Favoritada"] = False
     print(f"Contato: {lista_contato} desfavoritado com sucesso.")
    
     return 

def visualizando_favoritos(contatos):
    print("\nLista de contatos favoritos:")
    for indice, lista_contato in enumerate(contatos, start=1):
        if lista_contato["Favoritada"] == True:
         print(f"{indice}. [✓] {lista_contato['Nome']}.")
    return


def apagando_contato(contatos, lista_contato):
    contato_marcado = int(lista_contato) - 1

    if contato_marcado >= 0 and contato_marcado < len(contatos):
        contatos.pop(contato_marcado)
        print("Contato deletado com sucesso!")

    else:
        print("Índice inválido!")
    return

contatos = []

while True:
 print("\nMenu do Gerenciador de Lista de contatos:")
 print("1 - Adicionar o contato")
 print("2 - Lista de contatos")
 print("3 - Editar contato")
 print("4 - Favoritar")
 print("5 - Desfavoritar")
 print("6 - Lista dos favoritos")
 print("7 - Apagar contato")
 print("8 - Sair")

 opcao = input ("Digite sua escolha: ")

 if opcao == "1":
     nome  = input("Digite o nome: ")
     telefone = input("Digite o telefone: ")
     email  = input("Digite o email: ")
     adicionando_contatos(contatos, nome, telefone, email)

 elif opcao =="2":
     visualizcao_contatos(contatos)

 elif opcao =="3":
     visualizcao_contatos(contatos)
     indice_contato = input("Digite o indice que deseja editar: ")
     novo_nome = input("Digite o novo nome: ")
     novo_telefone = input("Digite o novo telefone: ")
     novo_email = input("Digite o novo email: ")
     editando_contato(contatos, indice_contato, novo_nome, novo_telefone, novo_email)

 elif opcao =="4":
     visualizcao_contatos(contatos)
     lista_contatos = input("Digite o indice da tafera que deseja favoritar: ")
     marcar_favorito(contatos, lista_contatos)
  
 elif opcao =="5":
     visualizcao_contatos(contatos)
     lista_contatos = input("Digite o indice da tafera que deseja desfavoritar: ")
     desmarcar_favorito(contatos, lista_contatos)

 elif opcao =="6":
     visualizando_favoritos(contatos)

 elif opcao =="7":
     lista_contatos = input("Digite o indice que deseja deletar: ")
     apagando_contato(contatos,lista_contatos)
     visualizcao_contatos(contatos)

 elif opcao == "8":
        break
     
