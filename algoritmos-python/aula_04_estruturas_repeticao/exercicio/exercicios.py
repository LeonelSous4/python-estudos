x = 3
while (x <= 12):
    print(x)
    x += 1
print(' ')

for i in range(3, 10, 2):
    print(i)



    # exercicio 1

    print('LANCHONETE')
    print('1 - Coxinha R$ 5,00')
    print('2 - Pastel R$ 7,00')
    print('3 - Café R$ 4,00')
    print('4 - Suco R$ 6,00')
    print('5 - SAIR')
    
    total = 0
    while True:
        escolha = int(input('Digite o número do produto que deseja comprar: '))
        qtde = int(input('Digite a quantidade: '))
        if escolha == 5:
            break
        elif escolha == 1:
            total += 5 * qtde
            print(total)
        elif escolha == 2:
            total += 7 * qtde   
            print(total)
        elif escolha == 3:
            total += 4 * qtde
            print(total)
        elif escolha == 4:
            total += 6 * qtde
            print(total)
        else:
            print('Opção inválida. Tente novamente.')

    print(f'Total: R$ {total}')


