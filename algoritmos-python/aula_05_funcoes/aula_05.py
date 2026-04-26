# =============================================================================
#  AULA 05 — Funções
# =============================================================================
#
#  Tópicos desta aula:
#   1. O que é uma função e por que usar?
#   2. Definindo e chamando funções (def)
#   3. Parâmetros e argumentos
#   4. Parâmetros com valor padrão (opcionais)
#   5. Retorno de valores (return)
#   6. Escopo de variáveis (local vs global)
#   7. A instrução global
#   8. Tratamento de erros (try / except)
#   9. Funções lambda (funções anônimas)
#  10. Exercícios práticos
#
# =============================================================================


# =============================================================================
# 1. O QUE É UMA FUNÇÃO E POR QUE USAR?
# =============================================================================
# Uma função é um bloco de código com um nome, que pode ser chamado (executado)
# quantas vezes quiser, de qualquer lugar do programa.
#
# Benefícios:
#   ✅ Evita repetição de código (DRY: Don't Repeat Yourself)
#   ✅ Organiza o programa em partes menores e mais fáceis de entender
#   ✅ Facilita a manutenção (corrigir em um lugar corrige em todo lugar)
#   ✅ Permite reutilização do código


# =============================================================================
# 2. DEFININDO E CHAMANDO FUNÇÕES
# =============================================================================
# Sintaxe:
#   def nome_da_funcao():
#       # corpo da função (indentado com 4 espaços)
#
# Para chamar (executar) a função:
#   nome_da_funcao()

def separador():
    """Imprime uma linha separadora."""
    print("_" * 60)

def ola_mundo():
    """Imprime uma saudação."""
    print("Olá, Mundo!")

# Chamando as funções:
ola_mundo()
separador()
ola_mundo()
separador()
print()

# 💡 As aspas dentro da função (""" """) se chamam docstring:
#    é uma documentação da função. Boa prática!
#    Você pode ler ela com help(nome_da_funcao) ou funcao.__doc__
print(ola_mundo.__doc__)
print()


# =============================================================================
# 3. PARÂMETROS E ARGUMENTOS
# =============================================================================
# Parâmetros são variáveis declaradas na função.
# Argumentos são os valores passados quando a função é chamada.
#
# Sintaxe:
#   def funcao(param1, param2):
#       ...
#
# Chamada:
#   funcao(valor1, valor2)

def subtrai(x, y):
    """Subtrai y de x e exibe o resultado."""
    resultado = x - y
    print(f"{x} - {y} = {resultado}")

subtrai(10, 5)     # x=10, y=5 → 5
subtrai(30, 12)    # x=30, y=12 → 18
subtrai(7, 20)     # x=7, y=20 → -13
print()

# --- Passagem por posição vs por nome ---
def apresentar(nome, idade):
    print(f"Nome: {nome}, Idade: {idade}")

apresentar("Ana", 25)            # por posição
apresentar(idade=30, nome="Leo") # por nome (ordem não importa)
print()

# --- Número variável de argumentos (*args) ---
# Quando não sabemos quantos argumentos virão, usamos *args
def somar_tudo(*numeros):
    """Soma qualquer quantidade de números."""
    total = 0
    for n in numeros:
        total += n
    return total

print(somar_tudo(1, 2, 3))         # 6
print(somar_tudo(10, 20, 30, 40))  # 100
print()


# =============================================================================
# 4. PARÂMETROS COM VALOR PADRÃO (OPCIONAIS)
# =============================================================================
# Você pode definir um valor padrão para um parâmetro.
# Se o argumento não for passado, o padrão é usado.
#
# ⚠️ Parâmetros com padrão devem vir APÓS os sem padrão.

def soma(x=0, y=0, z=0):
    """Soma até 3 números (todos opcionais, padrão 0)."""
    resultado = x + y + z
    print(f"soma({x}, {y}, {z}) = {resultado}")

soma(10, 20, 30)  # 60
soma(2, 4)        # 6 (z = 0)
soma(3)           # 3 (y = 0, z = 0)
soma()            # 0 (todos zero)
print()


# =============================================================================
# 5. RETORNO DE VALORES — return
# =============================================================================
# A instrução return devolve um valor para quem chamou a função.
# Sem return, a função devolve None automaticamente.
#
# Diferença:
#   print() → apenas exibe na tela (não pode ser usado em cálculos)
#   return  → devolve o valor para uso posterior

def calcular_media(a, b, c):
    """Calcula e RETORNA a média de três valores."""
    media = (a + b + c) / 3
    return media   # devolve o valor, não imprime

# Agora podemos usar o resultado em outras expressões:
m = calcular_media(8.0, 7.0, 9.0)
print(f"Média: {m:.2f}")

# Comparação usando o retorno:
if calcular_media(7.0, 6.5, 8.0) >= 7.0:
    print("Aprovado!")
else:
    print("Reprovado.")
print()

# Uma função pode retornar múltiplos valores (como tupla):
def minmax(lista):
    """Retorna o menor e o maior valor de uma lista."""
    return min(lista), max(lista)

menor, maior = minmax([3, 1, 9, 5, 7])
print(f"Menor: {menor}, Maior: {maior}")
print()

# Exemplo da aula: soma1
def soma1(a=0, b=0, c=0):
    """Soma e retorna o resultado."""
    return a + b + c

resultado = soma1(5, 5, 5)
print(f"soma1(5, 5, 5) = {resultado}")
print()

# --- Função decorativa (do notebook original corrigida) ---
def caixa(texto):
    """Exibe o texto dentro de uma caixa de asteriscos."""
    tam = len(texto)
    if tam > 0:
        print('+', '-' * tam, '+')
        print('|', texto, '|')
        print('+', '-' * tam, '+')

caixa("JavaScript Python Java")
caixa("Python")
print()


# =============================================================================
# 6. ESCOPO DE VARIÁVEIS
# =============================================================================
# ESCOPO LOCAL: variável criada DENTRO de uma função
#   → existe apenas dentro dela. O código externo não a enxerga.
#
# ESCOPO GLOBAL: variável criada FORA de qualquer função
#   → pode ser lida de qualquer lugar, mas só alterada de fora.

# Exemplo: ovos local vs global
def fazer_omelete():
    ovos = 6    # variável LOCAL: existe só aqui dentro
    print(f"Ovos do omelete: {ovos}")

# Código principal (global):
ovos = 2        # variável GLOBAL
fazer_omelete()
print(f"Ovos do principal: {ovos}")   # ainda é 2! A função não mudou a global
print()

# Demonstração do erro de escopo:
def testar_escopo():
    valor_local = 100
    print(f"Dentro da função: {valor_local}")

testar_escopo()
# print(valor_local)  # ← isso causaria NameError: valor_local não existe aqui
print()


# =============================================================================
# 7. A INSTRUÇÃO global
# =============================================================================
# Permite que uma função ALTERE uma variável global.
# Use com cuidado — em geral é melhor usar return!

def fazer_omelete_global():
    global ovos      # avisa Python: quando disser 'ovos', use a global
    ovos = 6
    print(f"Ovos do omelete (com global): {ovos}")

ovos = 2
fazer_omelete_global()
print(f"Ovos do principal após global: {ovos}")   # agora é 6!
print()

# 💡 Boa prática: evite 'global'. Prefira passar como parâmetro e usar return.
# Versão mais limpa:
def calcular_ovos_omelete(ovos_globais):
    ovos_locais = 6
    print(f"Ovos do omelete (versão limpa): {ovos_locais}")
    return ovos_locais

ovos = 2
ovos = calcular_ovos_omelete(ovos)   # se quiser atualizar, atribua o retorno
print(f"Ovos do principal (versão limpa): {ovos}")
print()


# =============================================================================
# 8. TRATAMENTO DE ERROS — try / except
# =============================================================================
# Erros em Python se chamam "exceções" (exceptions).
# Em vez de deixar o programa travar, podemos capturar e tratar o erro.
#
# Sintaxe:
#   try:
#       # código que pode gerar erro
#   except TipoDoErro:
#       # o que fazer se o erro ocorrer

# Tipos comuns de erros:
#   ValueError       → tipo errado de dado (ex: int("abc"))
#   ZeroDivisionError → divisão por zero
#   TypeError        → operação inválida entre tipos
#   NameError        → variável não definida
#   IndexError       → índice fora do alcance

# --- Exemplo 1: ValueError ---
# Sem tratamento, isso travaria:
# x = int("abc")   # ValueError

# Com tratamento:
try:
    x = int("abc")
except ValueError:
    print("Erro: não é possível converter 'abc' para inteiro.")
print()

# --- Exemplo 2: ZeroDivisionError ---
try:
    resultado = 100 / 0
    print(resultado)
except ZeroDivisionError:
    print("Erro: divisão por zero não é permitida!")
print()

# --- Exemplo 3: Loop com validação (do notebook original, corrigido) ---
print("Validação de número inteiro (simulado):")
entradas = ["abc", "xyz", "42"]   # simulando digitações
for entrada in entradas:
    try:
        x = int(entrada)
        print(f"Número válido: {x}")
        break
    except ValueError:
        print(f"'{entrada}' não é um número válido. Tente novamente.")
print()

# Com input real (comentado):
# while True:
#     try:
#         x = int(input("Digite um número inteiro: "))
#         print(f"Você digitou: {x}")
#         break
#     except ValueError:
#         print("Entrada inválida! Digite apenas números inteiros.")

# --- Exemplo 4: except com múltiplos erros ---
def dividir(a, b):
    try:
        resultado = a / b
        return resultado
    except ZeroDivisionError:
        return "Erro: divisão por zero!"
    except TypeError:
        return "Erro: tipos incompatíveis!"

print(dividir(10, 2))      # 5.0
print(dividir(10, 0))      # Erro: divisão por zero!
print(dividir(10, "x"))    # Erro: tipos incompatíveis!
print()


# =============================================================================
# 9. FUNÇÕES LAMBDA (FUNÇÕES ANÔNIMAS)
# =============================================================================
# Lambda é uma forma compacta de criar funções simples em uma linha.
# Não têm nome próprio (por isso "anônimas") e servem para expressões curtas.
#
# Sintaxe:
#   lambda parâmetros: expressão
#
# Equivale a:
#   def funcao(parâmetros):
#       return expressão

# Exemplo 1: quadrado de um número
quadrado = lambda x: x * x
print(f"Quadrado de 4: {quadrado(4)}")    # 16
print(f"Quadrado de 7: {quadrado(7)}")    # 49

# Exemplo 2: dois parâmetros
potencia = lambda x, y: (x * x) * y
print(f"Potência: {potencia(2, 4)}")      # 16

# Exemplo 3: lambda com condição ternária
classifica = lambda n: "par" if n % 2 == 0 else "ímpar"
print(f"10 é {classifica(10)}")
print(f"7 é {classifica(7)}")

# Uso mais comum: como argumento de outras funções (ex: sorted, map, filter)
nomes = ["Zara", "Ana", "Leonardo", "Bia"]
nomes_ordenados = sorted(nomes, key=lambda nome: len(nome))   # ordena por tamanho
print("Nomes por tamanho:", nomes_ordenados)

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = list(filter(lambda n: n % 2 == 0, numeros))   # filtra os pares
print("Pares:", pares)

dobros = list(map(lambda n: n * 2, numeros))           # dobra cada número
print("Dobros:", dobros)
print()


# =============================================================================
# 10. EXERCÍCIOS PRÁTICOS
# =============================================================================

print("=" * 60)
print("EXERCÍCIOS")
print("=" * 60)

# --- Exercício 1: Validar comprimento de string ---
print("\nEx 1 — Validar comprimento de string:")

def validar_string(texto, minimo, maximo):
    """
    Verifica se o texto tem entre 'minimo' e 'maximo' caracteres.
    Retorna o texto se válido, ou None se inválido.
    """
    tam = len(texto)
    if minimo <= tam <= maximo:
        return texto
    return None

# Testando:
entradas = ["ab", "Python", "JavaScriptPythonJavaRuby"]
for e in entradas:
    resultado = validar_string(e, 4, 15)
    if resultado:
        print(f"  '{e}' (tam={len(e)}) → ✅ válida")
    else:
        print(f"  '{e}' (tam={len(e)}) → ❌ inválida (esperado 4-15 chars)")

# --- Exercício 2: Calculadora com funções ---
print("\nEx 2 — Calculadora:")

def somar(a, b): return a + b
def subtrair(a, b): return a - b
def multiplicar(a, b): return a * b
def dividir(a, b):
    if b == 0:
        return "Erro: divisão por zero"
    return a / b

operacoes = [
    (somar,        10, 5,  "10 + 5"),
    (subtrair,     10, 5,  "10 - 5"),
    (multiplicar,  10, 5,  "10 × 5"),
    (dividir,      10, 5,  "10 ÷ 5"),
    (dividir,      10, 0,  "10 ÷ 0"),
]
for func, a, b, descricao in operacoes:
    print(f"  {descricao} = {func(a, b)}")

# --- Exercício 3: Fatorial com função recursiva ---
print("\nEx 3 — Fatorial recursivo:")

def fatorial(n):
    """
    Calcula o fatorial de n de forma recursiva.
    fatorial(5) = 5 * 4 * 3 * 2 * 1 = 120
    """
    if n <= 1:
        return 1
    return n * fatorial(n - 1)

for n in [0, 1, 5, 6, 10]:
    print(f"  {n}! = {fatorial(n)}")

# --- Exercício 4: Verificar palíndromo ---
print("\nEx 4 — Palíndromos:")

def eh_palindromo(texto):
    """Verifica se o texto é igual lido de trás para frente."""
    texto_limpo = texto.lower().replace(" ", "")
    return texto_limpo == texto_limpo[::-1]   # [::-1] inverte a string

palavras = ["arara", "python", "ovo", "radar", "banana", "Ana"]
for palavra in palavras:
    resultado = "✅ palíndromo" if eh_palindromo(palavra) else "❌ não é palíndromo"
    print(f"  '{palavra}' → {resultado}")
