mochila = ["Livro", "caneta", "lapis"]
print(mochila[0][0])  # Imprime a primeira letra do primeiro item da mochila

print(" ")
print(" ")
print(" ")

mochila = ["livro", "caneta", "lapis"]
for  item in mochila:
    for letra in item:
        print(letra)  # Imprime cada letra de cada item da mochila


item = []
mercado = []

for i in range(3):
    item.append(input("Digite um item: "))
    mercado.append(int(input("Digite a quantidade: ")))
    item.append(float(input('Digite o preço: ')))
    mercado.append(item[:])
    item.clear()
    print(mercado)


   