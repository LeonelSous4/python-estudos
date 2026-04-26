# =============================================================================
#  AULA 04 — Algoritmos Iterativos — Estruturas de Repetição
# =============================================================================
#
#  Tópicos desta aula:
#   1. O que é um laço de repetição?
#   2. Operadores de atribuição (+=, -=, *=, /=, //=, **=, %=)
#   3. while — laço condicional
#   4. Variável contadora e acumuladora
#   5. break — interromper laço
#   6. continue — pular iteração
#   7. while True — laço infinito controlado
#   8. Truthy e Falsy (valores que se comportam como True/False)
#   9. for — laço de contagem
#  10. range() — gerando sequências
#  11. for em strings
#  12. Exercícios práticos
#
# =============================================================================


# =============================================================================
# 1. O QUE É UM LAÇO DE REPETIÇÃO?
# =============================================================================
# Laços (loops) permitem executar um bloco de código várias vezes sem precisar
# repetir o código manualmente.
#
# Python tem dois laços:
#   while → repete ENQUANTO uma condição for verdadeira
#   for   → repete para CADA ITEM de uma sequência


# =============================================================================
# 2. OPERADORES DE ATRIBUIÇÃO
# =============================================================================
# São atalhos para operações comuns sobre a própria variável.
#
#   x += 1   equivale a   x = x + 1
#   x -= 2   equivale a   x = x - 2
#   x *= 3   equivale a   x = x * 3
#   x /= 4   equivale a   x = x / 4
#   x //= 4  equivale a   x = x // 4
#   x **= 2  equivale a   x = x ** 2
#   x %= 3   equivale a   x = x % 3

x = 10
x += 5   # x = 15
x -= 3   # x = 12
x *= 2   # x = 24
print("x após += -= *=:", x)

y = 10
y /= 4     # y = 2.5
print("y /= 4:", y)

z = 10
z //= 4    # z = 2 (divisão inteira, descarta decimal)
print("z //= 4:", z)

p = 2
p **= 5    # p = 32 (2 elevado a 5)
print("2 ** 5 =", p)
print()


# =============================================================================
# 3. while — LAÇO CONDICIONAL
# =============================================================================
# Sintaxe:
#   while (condição):
#       # bloco executado enquanto a condição for True
#
# ⚠️ Sempre atualize a variável da condição dentro do laço,
#    senão ele vai rodar para sempre (loop infinito)!

# Exemplo 1: imprimir potências de 2 até 1000
print("Potências de 2 até 1000:")
x = 1
while x <= 1000:
    print(x, end=" ")
    x = x * 2   # ou x *= 2
print()
print()

# Exemplo 2: tabuada do 7
print("Tabuada do 7:")
i = 1
while i <= 10:
    print(f"7 x {i} = {7 * i}")
    i += 1
print()


# =============================================================================
# 4. VARIÁVEL CONTADORA E ACUMULADORA
# =============================================================================
# Contadora → conta quantas vezes algo aconteceu
# Acumuladora → vai somando (ou multiplicando) valores ao longo do laço

# Exemplo: média de 4 provas
print("Calculando média de 4 provas:")
notas = [8.0, 7.5, 9.0, 6.5]   # lista simulando as notas
soma = 0.0    # acumuladora
prova = 0     # contadora

while prova < 4:
    soma += notas[prova]
    prova += 1

media = soma / 4
print(f"Soma: {soma}, Média: {media:.2f}")
print()

# Exemplo com entrada do usuário (comentado para não pausar):
# soma = 0
# prova = 1
# while prova <= 4:
#     nota = float(input(f"Digite a nota da prova {prova}: "))
#     soma += nota
#     prova += 1
# print(f"Média: {soma / 4:.2f}")


# =============================================================================
# 5. break — INTERROMPER O LAÇO
# =============================================================================
# O break encerra imediatamente o laço, independente da condição.

print("Procurando número 5 na sequência:")
i = 1
while i <= 10:
    if i == 5:
        print(f"Encontrei o {i}! Parando.")
        break
    print(i, end=" ")
    i += 1
print()
print()

# Exemplo: menu que para ao digitar 'sair' (comentado)
# while True:
#     mensagem = input("Digite algo (ou 'sair' para encerrar): ")
#     if mensagem == 'sair':
#         break
#     print(f"Você disse: {mensagem}")
# print("Programa encerrado.")


# =============================================================================
# 6. continue — PULAR UMA ITERAÇÃO
# =============================================================================
# O continue pula o restante do bloco atual e volta para o início do laço.

print("Números de 1 a 10, pulando os pares:")
i = 0
while i < 10:
    i += 1
    if i % 2 == 0:
        continue         # pula o print abaixo se for par
    print(i, end=" ")
print()
print()

# Exemplo prático: sistema de login (simulado)
usuarios_validos = ["admin", "Maria", "Leo"]
usuario = "Pedro"   # simulando um usuário inválido

print("Sistema de login (simulado):")
tentativas = 0
while tentativas < 3:
    if usuario not in usuarios_validos:
        print(f"Usuário '{usuario}' não encontrado. Tente novamente.")
        tentativas += 1
        continue
    print(f"Bem-vindo, {usuario}!")
    break
else:
    print("Número de tentativas esgotado.")
print()


# =============================================================================
# 7. while True — LAÇO INFINITO CONTROLADO
# =============================================================================
# while True cria um laço que nunca termina sozinho.
# Usamos break para sair quando necessário.
# É muito útil para menus e validações de entrada.

# Exemplo: validação de entrada positiva (simulado com lista)
entradas = [0, -5, 3]   # simulando o que o usuário digitaria
indice = 0
numero = entradas[indice]

print("Validando número positivo (simulado):")
while True:
    if numero > 0:
        break
    indice += 1
    numero = entradas[indice]
    print(f"  Tentativa com {entradas[indice - 1]}: inválido.")

print(f"Número válido encontrado: {numero}")
print()

# Exemplo comentado com input real:
# while True:
#     numero = int(input("Digite um número maior que 0: "))
#     if numero > 0:
#         break
#     print("Número inválido! Tente novamente.")
# print(f"Você digitou {numero}.")


# =============================================================================
# 8. TRUTHY e FALSY
# =============================================================================
# Em Python, certos valores são interpretados como False em condições:
#   False, 0, 0.0, "", [], {}, None → são FALSY (se comportam como False)
#   Qualquer outro valor             → é TRUTHY (se comporta como True)
#
# Isso permite fazer verificações mais enxutas:

nome = ""            # string vazia → Falsy
while not nome:      # "enquanto nome for 'falso' (vazio)"
    nome = "Maria"   # simulando entrada
    print(f"Nome era vazio, agora é: {nome}")

print(f"Nome final: {nome}")
print()

# Exemplos de Falsy e Truthy:
valores = [0, 1, "", "olá", [], [1, 2], None, True, False]
for v in valores:
    print(f"  {repr(v):15} → {'Truthy' if v else 'Falsy'}")
print()


# =============================================================================
# 9. for — LAÇO DE CONTAGEM
# =============================================================================
# O for percorre uma sequência (range, string, lista, etc.)
# e executa o bloco para cada item.
#
# Sintaxe:
#   for variável in sequência:
#       # bloco

print("Contando de 0 a 4:")
for x in range(5):      # range(5) gera: 0, 1, 2, 3, 4
    print(x, end=" ")
print()
print()


# =============================================================================
# 10. range() — GERANDO SEQUÊNCIAS
# =============================================================================
# range(fim)              → de 0 até fim-1, passo 1
# range(início, fim)      → de início até fim-1, passo 1
# range(início, fim, passo) → personaliza início, fim e passo

print("range(1, 10, 2) — ímpares de 1 a 9:")
for x in range(1, 10, 2):
    print(x, end=" ")
print()

print("range(10, 0, -2) — de 10 a 2 de 2 em 2 (decrescente):")
for x in range(10, 0, -2):
    print(x, end=" ")
print()
print()

# Tabuada com for:
numero = 5
print(f"Tabuada do {numero}:")
for i in range(1, 11):
    print(f"  {numero} x {i:2} = {numero * i}")
print()


# =============================================================================
# 11. for EM STRINGS
# =============================================================================
# O for pode percorrer cada caractere de uma string diretamente.

frase = "Python"
print("Percorrendo a string 'Python':")
for letra in frase:
    print(letra, end=" ")
print()
print()

# Percorrendo com índice usando range + len:
frase = "logica de programacao"
print("Com índice:")
for i in range(len(frase)):
    print(f"  [{i}] = {frase[i]}")
print()

# Contar vogais em uma string:
texto = "Programacao em Python"
vogais = "aeiouAEIOU"
contagem = 0
for letra in texto:
    if letra in vogais:
        contagem += 1
print(f"Texto: '{texto}'")
print(f"Número de vogais: {contagem}")
print()


# =============================================================================
# 12. EXERCÍCIOS PRÁTICOS
# =============================================================================

print("=" * 50)
print("EXERCÍCIOS")
print("=" * 50)

# --- Exercício 1: Números pares em um intervalo ---
print("\nEx 1 — Pares entre 1 e 20:")
contador = 1
while contador <= 20:
    if contador % 2 == 0:
        print(contador, end=" ")
    contador += 1
print()

# --- Exercício 2: Média com for ---
print("\nEx 2 — Média dos pares de 1 a 100:")
soma = 0
qtd = 0
for i in range(1, 101):
    if i % 2 == 0:
        soma += i
        qtd += 1
media = soma / qtd
print(f"Soma dos pares: {soma}, Quantidade: {qtd}, Média: {media:.2f}")

# --- Exercício 3: Fatorial com while ---
print("\nEx 3 — Fatorial de 6:")
n = 6
fatorial = 1
i = 1
while i <= n:
    fatorial *= i
    i += 1
print(f"{n}! = {fatorial}")

# --- Exercício 4: Sequência de Fibonacci ---
print("\nEx 4 — Fibonacci até 100:")
a, b = 0, 1
while a <= 100:
    print(a, end=" ")
    a, b = b, a + b
print()

# --- Exercício 5: Triângulo de asteriscos ---
print("\nEx 5 — Triângulo:")
for i in range(1, 6):
    print("*" * i)
