def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b != 0:
        return a / b
    return 'Erro: divisão por zero'

import os

while True:

    print('CALCULADORA\n')

    print('''
Escolha uma operação:

1 - Soma
2 - Subtração
3 - Multiplicação
4 - Divisão
5 - Sair
''')

    opcao = input('Opção: ')

    if opcao == '1':
        print('\nOpção escolhida: Soma\n')

    elif opcao == '2':
        print('\nOpção escolhida: Subtração\n')

    elif opcao == '3':
        print('\nOpção escolhida: Multiplicação\n')

    elif opcao == '4':
        print('\nOpção escolhida: Divisão\n')

    elif opcao == '5':
        print('Programa encerrado.')
        os.system('cls')
        break

    else:
        print('Opção inválida.\n')
        continue

    a = float(input('\nDigite o primeiro número: '))
    b = float(input('Digite o segundo número: '))

    if opcao == '1':
        print(f'\nResultado: {soma(a, b)}\n')

    elif opcao == '2':
        print(f'\nResultado: {subtracao(a, b)}\n')

    elif opcao == '3':
        print(f'\nResultado: {multiplicacao(a, b)}\n')

    elif opcao == '4':
        print(f'\nResultado: {divisao(a, b)}\n') 

    input('\nPressione Enter para continuar...')
    os.system('cls')