
valor_total = 0
pessoas = 0
idade = 0

while True: 
    num = int(input('Digite sua idade: '))
    if num < 3 and num > 0:
        print('Entrada gratuita')
        valor_total += 0
        pessoas += 1
        idade += num
    elif num < 12 and num >= 3:
        print('Entrada R$ 15,00')
        valor_total += 15
        pessoas += 1
        idade += num
    elif num >= 12:
        print('Entrada R$ 30,00')
        valor_total += 30
        pessoas += 1
        idade += num
    elif num == 0:
        print('Encerrando o programa...')
        break

media = idade / pessoas

print(f'Valor total arrecadado: R$ {valor_total}')
print(f'Quantidade de pessoas: {pessoas}')
print(f'Média de idade: {media} anos')
  