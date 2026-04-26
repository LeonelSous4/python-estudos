# =============================================================================
#  AULA 03 — Estruturas de Seleção (Decisão)
# =============================================================================
#
#  Tópicos desta aula:
#   1. Operadores relacionais (comparação)
#   2. Operadores lógicos (and, or, not)
#   3. Ordem de precedência completa
#   4. Estrutura if / else
#   5. Estrutura if / elif / else (múltiplas condições)
#   6. if aninhado (if dentro de if)
#   7. Operador ternário (if em uma linha)
#   8. Exercícios práticos
#
# =============================================================================


# =============================================================================
# 1. OPERADORES RELACIONAIS (de comparação)
# =============================================================================
# Comparam dois valores e retornam True ou False.
#
#   ==   → igual a
#   !=   → diferente de
#   >    → maior que
#   <    → menor que
#   >=   → maior ou igual a
#   <=   → menor ou igual a

print(5 == 5)    # True
print(5 != 3)    # True
print(10 > 3)    # True
print(10 < 3)    # False
print(5 >= 5)    # True
print(4 <= 3)    # False
print()


# =============================================================================
# 2. OPERADORES LÓGICOS
# =============================================================================
# Combinam condições booleanas.
#
#   and → E (conjunção): True somente se AMBAS as condições forem True
#   or  → OU (disjunção): True se PELO MENOS UMA condição for True
#   not → NÃO (negação): inverte o valor (True vira False, e vice-versa)
#
# Tabela verdade:
#
#   A      B      A and B    A or B    not A
#   True   True     True       True     False
#   True   False    False      True     False
#   False  True     False      True     True
#   False  False    False      False    True

print(True and True)    # True
print(True and False)   # False
print(False or True)    # True
print(False or False)   # False
print(not True)         # False
print(not False)        # True
print()

# Exemplos práticos:
idade = 20
tem_habilitacao = True

pode_dirigir = idade >= 18 and tem_habilitacao
print("Pode dirigir?", pode_dirigir)   # True

nota = 6.5
faltas = 12
aprovado = nota >= 7.0 and faltas <= 10
print("Aprovado?", aprovado)   # False (nota baixa e muitas faltas)
print()


# =============================================================================
# 3. ORDEM DE PRECEDÊNCIA COMPLETA
# =============================================================================
# Da maior prioridade (executada primeiro) para a menor:
#
#   1. ()           → parênteses
#   2. **           → potência
#   3. *, /, //, %  → multiplicação, divisão, divisão inteira, módulo
#   4. +, -         → adição, subtração
#   5. ==, !=, >, <, >=, <=  → relacionais
#   6. not          → negação
#   7. and          → conjunção
#   8. or           → disjunção
#   9. =            → atribuição

# Exemplos:
print(2 + 3 * 4 > 10 and not False)  # True
# Resolução passo a passo:
# 1. 3 * 4 = 12
# 2. 2 + 12 = 14
# 3. 14 > 10 = True
# 4. not False = True
# 5. True and True = True
print()


# =============================================================================
# 4. ESTRUTURA if / else
# =============================================================================
# Permite executar blocos de código diferentes dependendo de uma condição.
#
# Sintaxe:
#   if (condição):
#       # código executado se a condição for True
#   else:
#       # código executado se a condição for False
#
# ⚠️ ATENÇÃO: a indentação (recuo) é obrigatória em Python!
#             Use 4 espaços (ou Tab). É ela que define o bloco de código.

# Exemplo simples:
temperatura = 35

if temperatura > 30:
    print("Está calor! Beba água.")
else:
    print("Temperatura agradável.")
print()

# Verificar par ou ímpar:
numero = 31
if numero % 2 == 0:
    print(f"{numero} é PAR")
else:
    print(f"{numero} é ÍMPAR")
print()


# =============================================================================
# 5. ESTRUTURA if / elif / else (múltiplas condições)
# =============================================================================
# elif = "else if" = "senão, se..."
# Usado quando há mais de duas possibilidades.
#
# Sintaxe:
#   if (condição 1):
#       ...
#   elif (condição 2):
#       ...
#   elif (condição 3):
#       ...
#   else:
#       ...  # nenhuma das anteriores

# Exemplo: Conceito de nota
nota = 7.5

if nota >= 9.0:
    conceito = "A — Excelente"
elif nota >= 7.0:
    conceito = "B — Bom"
elif nota >= 5.0:
    conceito = "C — Regular"
else:
    conceito = "D — Reprovado"

print(f"Nota: {nota} → Conceito: {conceito}")
print()

# Exemplo: Faixa etária
idade = 17

if idade < 12:
    faixa = "Criança"
elif idade < 18:
    faixa = "Adolescente"
elif idade < 60:
    faixa = "Adulto"
else:
    faixa = "Idoso"

print(f"Idade: {idade} → Faixa: {faixa}")
print()


# =============================================================================
# 6. if ANINHADO (if dentro de if)
# =============================================================================
# Quando precisamos testar condições dentro de outras condições.

usuario = "admin"
senha = "1234"

# if aninhado:
if usuario == "admin":
    if senha == "1234":
        print("✅ Login bem-sucedido!")
    else:
        print("❌ Senha incorreta.")
else:
    print("❌ Usuário não encontrado.")
print()

# O mesmo pode ser feito com 'and' em uma linha só:
if usuario == "admin" and senha == "1234":
    print("✅ Login bem-sucedido! (versão com and)")
print()


# =============================================================================
# 7. OPERADOR TERNÁRIO (if em uma linha)
# =============================================================================
# Para casos simples, o Python permite escrever um if/else em uma linha.
# Sintaxe:
#   valor_se_true  if  condição  else  valor_se_false

x = 10
resultado = "par" if x % 2 == 0 else "ímpar"
print(f"{x} é {resultado}")

# Equivalente ao:
# if x % 2 == 0:
#     resultado = "par"
# else:
#     resultado = "ímpar"
print()


# =============================================================================
# 8. EXERCÍCIOS PRÁTICOS
# =============================================================================

print("=" * 50)
print("EXERCÍCIOS")
print("=" * 50)

# --- Exercício 1: Expressões booleanas ---
print("\nEx 1 — Verdadeiro ou Falso?")

if 2 + 5 > 4:
    print("2 + 5 > 4 → verdadeiro")
else:
    print("2 + 5 > 4 → falso")

if 7 // 3 == 1 + 1:
    print("7 // 3 == 2 → verdadeiro")
else:
    print("7 // 3 == 2 → falso")
# 7 // 3 = 2 e 1 + 1 = 2, então True ✅

if 3**2 + 4**2 == 25:
    print("3² + 4² == 25 → verdadeiro")
else:
    print("3² + 4² == 25 → falso")
# 9 + 16 = 25 → True ✅

# --- Exercício 2: Par ou ímpar + comparação ---
print("\nEx 2 — Par/Ímpar e Comparação:")
n = 31
if n % 2 == 0:
    print(f"{n} é par")
else:
    print(f"{n} é ímpar")

menor = min(34, 29, 31)
if menor < 30:
    print(f"O menor valor ({menor}) é menor que 30 → verdadeiro")
else:
    print(f"O menor valor ({menor}) é menor que 30 → falso")

# --- Exercício 3: Calculadora de IMC ---
print("\nEx 3 — Calculadora de IMC:")
peso = 70.0   # kg
altura = 1.75 # metros
imc = peso / (altura ** 2)

print(f"IMC: {imc:.2f}")

if imc < 18.5:
    classificacao = "Abaixo do peso"
elif imc < 25.0:
    classificacao = "Peso normal"
elif imc < 30.0:
    classificacao = "Sobrepeso"
elif imc < 35.0:
    classificacao = "Obesidade grau I"
elif imc < 40.0:
    classificacao = "Obesidade grau II"
else:
    classificacao = "Obesidade grau III"

print(f"Classificação: {classificacao}")

# --- Exercício 4: Maior de três números ---
print("\nEx 4 — Maior de três números:")
a, b, c = 15, 42, 27

if a >= b and a >= c:
    maior = a
elif b >= a and b >= c:
    maior = b
else:
    maior = c

print(f"Números: {a}, {b}, {c} → Maior: {maior}")
# Alternativa mais simples com max():
print(f"Com max(): {max(a, b, c)}")
