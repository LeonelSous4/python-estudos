

# sacar dinheiro caixa eletronico, o programa deve informar a quantidade de notas de cada valor que deve ser entregue.
valor = int(input("Digite um valor : "))

while True: 
    if valor >= 100:
        cont100 = valor // 100
        valor = valor - cont100 * 100
        print(f'{cont100} nota(s) de R$ 100,00')
        if not valor:
            break

    elif valor >= 50:
        cont50 = valor // 50
        valor = valor - cont50 * 50
        print(f'{cont50} nota(s) de R$ 50,00')
        if not valor:
            break

    elif valor >= 20:
        cont20 = valor // 20
        valor = valor - cont20 * 20
        print(f'{cont20} nota(s) de R$ 20,00')
        if not valor:
            break
    elif valor >= 10:
        cont10 = valor // 10
        valor = valor - cont10 * 10
        print(f'{cont10} nota(s) de R$ 10,00')
        if not valor:
            break
    elif valor >= 5:
        cont5 = valor // 5
        valor = valor - cont5 * 5
        print(f'{cont5} nota(s) de R$ 5,00')
        if not valor:
            break
    elif valor >= 2:
        cont2 = valor // 2
        valor = valor - cont2 * 2
        print(f'{cont2} nota(s) de R$ 2,00')
        if not valor:
            break
    elif valor >= 1:
        cont1 = valor // 1
        valor = valor - cont1 * 1
        print(f'{cont1} nota(s) de R$ 1,00')
    else:
        break
  