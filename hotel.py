print("Preencha os dados do hospede:")
nome = (input("Nome: "))
email = (input("Email: "))
telefone = (input("Telefone: "))


print("Qual o tipo de quarto:")
print ("1 - Solteiro")
print ("2 - Suite")

tipoquarto = input("Escolha (1 ou 2 ): ")

if tipoquarto == "1":
    print("Tipo de quarto: Solteiro")
    disponivel = input("Tem quarto Solteiro disponível? (s ou n): ")
    if disponivel == "s":
        print("Temos quartos de solteiro disponíveis")
    else:
        print("Não temos quartos de solteiro disponíveis")

elif tipoquarto == "2":
    print("Tipo de quarto: Suite")
    disponivel = input("Tem quarto Suite disponível? (s ou n): ")
    if disponivel == "s":
        print("Temos suites disponíveis")
    else:
        print("Não temos suites disponíveis")

else:
    print("Opção inválida!")