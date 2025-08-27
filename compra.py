forma_pgto = int(input(
    "Qual a forma de pagamento? \n [1] cartao \n [2] Pix \n [3] Dinheiro \n [4] Outro \n"
    ""))
valor = float(input("Qual o valor a ser pago?"))


if (forma_pgto == 1 and valor > 20):

    print("Venda realizada")

elif (forma_pgto == 2 and valor > 0):

    print("Venda realizada")

elif (forma_pgto == 3 and valor > 0):
    valrecebido = float(input("Qual o valor recebido?"))

    if (valor == valrecebido):

        print("Venda realizada")

    else:

        print("Venda cancelada")


elif (forma_pgto == 4):

    print("Venda cancelada")

else:

    print("Venda cancelada")
