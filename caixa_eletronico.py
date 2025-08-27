senha_correta = ["4321", "0000", "1234"]
tentativas = 0
while tentativas < 3:
    senha = input("Senha: ")
    if senha in senha_correta:
        print("Acesso liberado.")
        break
    else:
        print("Senha incorreta.")
        tentativas += 1
if tentativas == 3:
    print("Acesso bloqueado.")
