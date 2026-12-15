def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return "Erro: divisão por zero não é permitida"
    return a / b


print("=== CALCULADORA EM PYTHON ===")

while True:
    print("\nEscolha uma operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("0 - Sair")

    opcao = input("Opção: ")

    if opcao == "0":
        print("Encerrando a calculadora...")
        break

    if opcao not in ["1", "2", "3", "4"]:
        print("Opção inválida!")
        continue

    try:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))

        if opcao == "1":
            print(f"Resultado: {soma(n1, n2)}")
        elif opcao == "2":
            print(f"Resultado: {subtracao(n1, n2)}")
        elif opcao == "3":
            print(f"Resultado: {multiplicacao(n1, n2)}")
        elif opcao == "4":
            print(f"Resultado: {divisao(n1, n2)}")

    except ValueError:
        print("Erro: digite apenas números!")

 
