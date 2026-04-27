# Listas 
# Listas são mutáveis, ou seja, podem ser alteradas depois de criadas.
# Listas são ordenadas, ou seja, os elementos têm uma posição definida.
# Listas são heterogêneas, ou seja, podem conter elementos de tipos diferentes.
# estrutura de dados dinamica, ou seja, pode crescer ou diminuir conforme necessário.
# indexado em valores inteiros, ou seja, cada elemento tem um índice associado a ele.
# representado por colchetes [] e os elementos são separados por vírgulas.


def espaco():
    print("  ")
    print("  ")
    print("  ")
    print("  ")




Mochila = ['caderno', 'caneta', 'lápis', 'borracha']
print(f" Lista: {Mochila}")

Mochila[2] = 'apontador'
print(f" Lista Atualizada: {Mochila}")


Mochila.append('estojo') # Adiciona um elemento ao final da lista
print(f" Lista com novo elemento: {Mochila}")

Mochila.insert(1, 'régua') # Adiciona um elemento em uma posição específica
print(f" Lista com novo elemento na posição 1: {Mochila}")

Mochila.remove('caneta') # Remove um elemento específico da lista
print(f" Lista sem o elemento 'caneta': {Mochila}")

del Mochila[0] # Remove o elemento na posição 0
print(f" Lista sem o elemento na posição 0: {Mochila}")


espaco()

lista_original = [1, 2, 3, 4, 5]
lista_refrencia = lista_original # Cria uma cópia da lista original

print(f" Lista Original: {lista_original}")
print(f" Lista Referência: {lista_refrencia}")



lista_refrencia[0] = 10 # Adiciona um elemento à lista de referência
print(f" Lista Original após modificação: {lista_original}")
print(f" Lista Referência após modificação: {lista_refrencia}")
# mudou nos 2 porque as listas são mutáveis e a variável lista_refrencia aponta para a mesma lista que lista_original. Portanto, qualquer modificação feita em lista_refrencia também afetará lista_original, pois ambas as variáveis estão referenciando o mesmo objeto na memória.


espaco()

# copia

lista_original = [1, 2, 3, 4, 5]
lista_copia = lista_original[:] # Cria uma cópia da lista original

print(f" Lista Original: {lista_original}")
print(f" Lista Cópia: {lista_copia}")

espaco()

# agora, modificando a lista_copia, a lista_original não será afetada, pois são listas diferentes na memória.

lista_original = [1, 2, 3, 4, 5]
lista_copia[0] = 10 # Modifica a lista cópia

print(f" Lista Original: {lista_original}")
print(f" Lista Cópia: {lista_copia}")