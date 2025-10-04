def maior_numero(numero1: int, numero2: int, numero3: int):
    if numero1 >= numero2 and numero1 >= numero3:
        return numero1
    elif numero2 >= numero1 and numero2 >= numero3:
        return numero2
    elif numero3 >= numero1 and numero3 >= numero2:
        return numero3

numero1 = int(input("Digite o 1º número: "))
numero2 = int(input("Digite o 2º número: "))
numero3 = int(input("Digite o 3º número: "))


print(maior_numero(numero1,numero2,numero3))

