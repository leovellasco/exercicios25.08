
qtd_pessoas = int(input("Quantas pessoas vão entrar?"))

i = 0

while (i < qtd_pessoas):
    print(f"\nFaltam {qtd_pessoas} pessoas a serem verificadas")
    idade = int(input("Qual a idade?"))

    if idade >= 18:

        print("Entrada liberada!")

    elif idade >= 16:

        print("Precisa de autorização.")

    else:
        print("Entrada negada")

    qtd_pessoas -= 1

if qtd_pessoas == 0:
    print(f"Todas as pessoas já foram verificadas!")
