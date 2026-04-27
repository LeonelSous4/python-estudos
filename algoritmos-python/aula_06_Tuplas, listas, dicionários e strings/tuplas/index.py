# tuplas

# tuplas são imutáveis, ou seja, não podem ser alteradas depois de criadas.
# Em JavaScript, o paralelo mais próximo seria usar Object.freeze() em um array,
# ou melhor ainda, usar const com um array (embora const ainda permita mutação).
# Tuplas em Python são como "arrays imutáveis" - não podem ter elementos adicionados,
# removidos ou modificados após a criação. 


# representada por () parenteses
mochila = ('maçã', 'banana', 'laranja', 'uva', 'abacaxi')
print(mochila)

print(f"{mochila[0]}")  # acessando o primeiro elemento da tupla
print(f"{mochila[1]}")  # acessando o segundo elemento da tupla
print(f"{mochila[2]}")  # acessando o terceiro elemento da tupla
print(f"{mochila[3]}")  # acessando o quarto elemento da tupla
print(f"{mochila[4]}")  # acessando o quinto elemento da tupla
print(f"{mochila[-1]}") # acessando o último elemento da tupla


# mochila[0] = 'pera'  # isso vai gerar um erro, pois tuplas são imutáveis


# pegando mais dados de uma vez

print(f"{mochila[0:3]}")  # pegando os três primeiros elementos da tupla
print(f"{mochila[1:4]}")  # pegando os elementos do segundo ao quarto da tupla
print(f"{mochila[:3]}")   # pegando os três primeiros elementos da tupla
print(f"{mochila[2:]}")   # pegando os elementos do terceiro em diante da tupla
print(f"{mochila[-3:]}")  # pegando os três últimos elementos da tupla


for item in mochila:
    print(f'itens da mochila: {item}')  # iterando sobre os elementos da tupla e imprimindo cada um




# desempacotamento de tuplas e paraemetros de função

# esse asterisco é usado para desempacotar os elementos de uma tupla ou lista em uma função que aceita um número variável de argumentos.

def soma(*num):
    acumulador = 0
    print(f'os números são: {num}')
    for n in num:
        acumulador += n
    return acumulador


print(f'Resultado: {soma(1, 2, 3, 4, 5)}')  # passando vários números para a função soma usando o operador de desempacotamento
print(f'Resultado: {soma(1654, 4252, 3254, 478754, 717585)}')  # passando vários números para a função soma usando o operador de desempacotamento
