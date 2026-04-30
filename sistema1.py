codigos = []
nomes = []
precos = []
estoques = []
hist_prod = []
hist_qtd = []
hist_val = []

tentativas = 3

# LOGIN
while tentativas > 0:
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuario == "admin" and senha == "1234":
        print("\033[32mLogin realizado com sucesso!\033[0m")
        break
    else:
        tentativas -= 1
        print("\033[31mErro!\033[0m" + f" você possui {tentativas} tentativas restantes")

if tentativas == 0:
    print("\033[31mSISTEMA BLOQUEADO!!!\033[0m")
    exit()

while True:
    print("\n1. Cadastrar produto")
    print("2. Listar produtos")
    print("3. Atualizar estoque")
    print("4. Realizar vendas")
    print("5. Relatórios")
    print("6. Sair")

    opcao = input("Escolha: ")

    match opcao:

        case "1":
            try:
                codigo = int(input("Código: "))
            except:
                print("Digite um número válido!")
                continue

            if codigo in codigos:
                print("Código já cadastrado!")
                continue

            nome = input("Nome: ")

            try:
                preco = float(input("Preço: "))
                qtd = int(input("Quantidade: "))
            except:
                print("Valores inválidos!")
                continue

            if preco < 0 or qtd < 0:
                print("Valores inválidos!")
                continue

            codigos.append(codigo)
            nomes.append(nome)
            precos.append(preco)
            estoques.append(qtd)

            print("\033[32mProduto cadastrado com sucesso!\033[0m")

        case "2":
            if len(codigos) == 0:
                print("Não há produtos cadastrados!")
            else:
                for i in range(len(codigos)):
                    print(codigos[i], "|", nomes[i], "|", precos[i], "|", estoques[i])

        case "3":
            try:
                codigo = int(input("Código do produto: "))
            except:
                print("Digite um número válido!")
                continue

            if codigo not in codigos:
                print("Produto não encontrado!\n")
                continue

            i = codigos.index(codigo)

            print("1. Adicionar")
            print("2. Remover")

            op = input("Escolha: ")

            try:
                qtd = int(input("Quantidade: "))
            except:
                print("Digite um número válido!")
                continue

            if qtd < 0:
                print("Não é possível inserir valores negativos!\n")
                continue

            if op == "1":
                estoques[i] += qtd
            elif op == "2":
                if estoques[i] >= qtd:
                    estoques[i] -= qtd
                else:
                    print("Estoque insuficiente!")
            else:
                print("Opção inválida!")

        case "4":
            try:
                codigo = int(input("Código: "))
            except:
                print("Digite um número válido!")
                continue

            if codigo not in codigos:
                print("Produto inexistente!")
                continue

            i = codigos.index(codigo)

            try:
                qtd = int(input("Quantidade a ser vendida: "))
            except:
                print("Digite um número válido!")
                continue

            if qtd <= 0:
                print("Quantidade inválida!")
                continue

            if qtd > estoques[i]:
                print("Não é possível concluir a venda, estoque insuficiente.\n")
                continue

            total = qtd * precos[i]
            estoques[i] -= qtd

            hist_prod.append(nomes[i])
            hist_qtd.append(qtd)
            hist_val.append(total)

            print("Venda concluída com sucesso!")

        case "5":
            print("1. Total vendido")
            print("2. Produto mais vendido")
            print("3. Maior estoque")
            print("4. Listar vendas")

            op = input("Escolha: ")

            if op == "1":
                print("Total:", sum(hist_val))

            elif op == "2":
                if len(hist_qtd) > 0:
                    maior = max(hist_qtd)
                    i = hist_qtd.index(maior)
                    print("Produto mais vendido:", hist_prod[i])
                else:
                    print("Nenhuma venda registrada!")

            elif op == "3":
                if len(estoques) > 0:
                    maior = max(estoques)
                    i = estoques.index(maior)
                    print("Maior estoque:", nomes[i])
                else:
                    print("Nenhum produto cadastrado!")

            elif op == "4":
                if len(hist_prod) == 0:
                    print("Nenhuma venda registrada!")
                else:
                    for i in range(len(hist_prod)):
                        print(hist_prod[i], hist_qtd[i], hist_val[i])

            else:
                print("Opção inválida!")

        case "6":
            print("*.Resumo.*")
            print("Produtos cadastrados:", len(codigos))
            print("Vendas realizadas:", len(hist_prod))
            print("Total vendido:", sum(hist_val))
            break

        case _:
            print("\033[34mOpção inválida!\033[0m")