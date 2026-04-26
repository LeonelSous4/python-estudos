# =============================================================================
#  AULA 02 — Dados, Variáveis e Comandos de Entrada e Saída
# =============================================================================
#
#  Tópicos desta aula:
#   1. Print e primeiros comandos
#   2. Tipos de dados (int, float, str, bool)
#   3. Variáveis e nomeação
#   4. Operadores aritméticos
#   5. Manipulação de strings (indexação, fatiamento, len)
#   6. Formatação de strings (%, .format(), f-string)
#   7. Entrada de dados com input()
#   8. Conversão de tipos (casting)
#   9. Exercícios práticos
#
# =============================================================================


# =============================================================================
# 1. PRINT — SAÍDA DE DADOS
# =============================================================================
# O print() exibe informações na tela. É o comando mais básico do Python.

print("Hello, World!")          # texto (string)
print(20 * 10)                  # expressão aritmética → resultado: 200
print("o resultado de 2 + 3 é:", 2 + 3)  # misturando texto e número
print()                         # linha em branco (útil para organizar a saída)


# =============================================================================
# 2. TIPOS DE DADOS
# =============================================================================
# Python tem 4 tipos primitivos principais:
#
#   int   → números inteiros          ex: 10, -3, 0
#   float → números com decimais      ex: 3.14, -0.5, 8.0
#   str   → texto (string)            ex: "olá", 'Python'
#   bool  → verdadeiro ou falso       ex: True, False
#
# Para descobrir o tipo de um valor, use type()

print(type(10))         # <class 'int'>
print(type(3.14))       # <class 'float'>
print(type("olá"))      # <class 'str'>
print(type(True))       # <class 'bool'>
print()


# =============================================================================
# 3. VARIÁVEIS
# =============================================================================
# Uma variável é um "apelido" que você dá a um espaço na memória para guardar
# um valor. Em Python não é preciso declarar o tipo — ele é inferido sozinho.
#
# Regras de nomeação:
#   ✅ pode usar letras, números e underscore (_)
#   ✅ deve começar com letra ou _
#   ❌ não pode começar com número
#   ❌ não pode usar palavras reservadas (if, for, while, def, etc.)
#   📌 convenção Python: usar snake_case (palavras_com_underline)

nome = "Maria"
idade = 22
altura = 1.68
esta_matriculada = True

print(nome, idade, altura, esta_matriculada)
print()

# Você pode reatribuir uma variável a qualquer momento:
contador = 1
contador = contador + 1   # agora é 2
print("Contador:", contador)
print()


# =============================================================================
# 4. OPERADORES ARITMÉTICOS
# =============================================================================
#
#   +   → adição
#   -   → subtração
#   *   → multiplicação
#   /   → divisão (sempre retorna float)
#   //  → divisão inteira (descarta a parte decimal)
#   %   → módulo (resto da divisão)
#   **  → potência
#   abs() → valor absoluto (ignora sinal negativo)

print("Adição:          ", 10 + 3)     # 13
print("Subtração:       ", 10 - 3)     # 7
print("Multiplicação:   ", 10 * 3)     # 30
print("Divisão:         ", 10 / 3)     # 3.333...
print("Divisão inteira: ", 10 // 3)    # 3
print("Módulo (resto):  ", 10 % 3)     # 1  (10 = 3*3 + 1)
print("Potência:        ", 2 ** 10)    # 1024
print("Absoluto:        ", abs(-15))   # 15
print("Mínimo:          ", min(34, 29, 31))  # 29
print("Máximo:          ", max(34, 29, 31))  # 34
print()

# Ordem de precedência (da maior para a menor prioridade):
#   1. Parênteses ()
#   2. Potência **
#   3. Multiplicação *, Divisão /, //, %
#   4. Adição +, Subtração -
print("Precedência: 2 + 3 * 4 =", 2 + 3 * 4)     # 14 (não 20!)
print("Com parêntese: (2 + 3) * 4 =", (2 + 3) * 4)  # 20
print()


# =============================================================================
# 5. STRINGS — TEXTO
# =============================================================================

# --- 5.1 Indexação ---
# Cada caractere de uma string tem uma posição (índice), começando em 0.
#
#   frase:   L  e  o  D  e  v
#   índice:  0  1  2  3  4  5
#   índice negativo: -6 -5 -4 -3 -2 -1

frase = "LeoDev"
print(frase[0])    # 'L' — primeiro caractere
print(frase[3])    # 'D'
print(frase[-1])   # 'v' — último caractere (índice negativo)
print()

# --- 5.2 Fatiamento (slicing) ---
# Sintaxe: string[início : fim]
# O índice de início é INCLUÍDO, o de fim é EXCLUÍDO.

palavra = "logica de programacao"
print(palavra[0:6])    # 'logica' — índices 0 ao 5
print(palavra[7:9])    # 'de'
print(palavra[10:])    # 'programacao' — do índice 10 até o final
print(palavra[:6])     # 'logica' — do início até o índice 5
print(palavra[::2])    # pula de 2 em 2 (step)
print()

# --- 5.3 Tamanho da string ---
# len() retorna o número de caracteres de uma string

texto = "Python é incrível"
print("Tamanho:", len(texto))  # 17
print()

# --- 5.4 Concatenação ---
# Unir strings com o operador +

s1 = "Leo Dev"
s1 = s1 + " é o melhor"
print(s1)  # 'Leo Dev é o melhor'

# Repetição com *
print(3 * "Python! ")  # 'Python! Python! Python! '
print()

# --- 5.5 Métodos úteis de string ---
msg = "  olá mundo  "
print(msg.strip())         # remove espaços das bordas → 'olá mundo'
print(msg.upper())         # tudo maiúsculo → '  OLÁ MUNDO  '
print(msg.lower())         # tudo minúsculo → '  olá mundo  '
print("olá".replace("olá", "oi"))  # substitui → 'oi'
print("a,b,c".split(","))  # divide → ['a', 'b', 'c']
print()


# =============================================================================
# 6. FORMATAÇÃO DE STRINGS
# =============================================================================

nota = 8.5
disciplina = "Matemática"

# --- 6.1 Forma antiga: operador % ---
# %f → float,  %d → inteiro,  %s → string
# .2f → 2 casas decimais
s = "Você tirou %.2f na prova de %s" % (nota, disciplina)
print(s)

# --- 6.2 Forma intermediária: .format() ---
# As chaves {} são substituídas pelos valores na ordem passada
s = "Você tirou {} na prova de {}".format(nota, disciplina)
print(s)

# Também dá para nomear:
s = "Você tirou {n} na prova de {d}".format(n=nota, d=disciplina)
print(s)

# --- 6.3 Forma moderna: f-string (recomendada!) ---
# Basta colocar 'f' antes da string e usar {} com o nome da variável
s = f"Você tirou {nota} na prova de {disciplina}"
print(s)

# Dentro das chaves você pode formatar também:
s = f"Você tirou {nota:.2f} na prova de {disciplina}"
print(s)
print()


# =============================================================================
# 7. ENTRADA DE DADOS — input()
# =============================================================================
# O input() para o programa, exibe uma mensagem e espera o usuário digitar.
# ATENÇÃO: input() SEMPRE retorna uma string, mesmo que o usuário digite número!

# Exemplo com string:
# nome = input("Digite seu nome: ")
# print(f"Olá {nome}, seja bem-vindo ao curso de Python!")

# Exemplo com número inteiro — precisamos converter com int():
# idade = int(input("Digite sua idade: "))
# print(f"Você tem {idade} anos.")

# Exemplo com número decimal — usamos float():
# altura = float(input("Digite sua altura: "))
# print(f"Sua altura é {altura:.2f} metros.")
print("(Exemplos de input() comentados para não pausar o programa)")
print()


# =============================================================================
# 8. CONVERSÃO DE TIPOS (CASTING)
# =============================================================================
# Às vezes precisamos converter um tipo em outro:
#
#   int("10")     → 10      (str para int)
#   float("3.14") → 3.14   (str para float)
#   str(42)       → "42"   (int para str)
#   int(3.9)      → 3      (float para int — trunca, não arredonda!)
#   round(3.9)    → 4      (arredonda)

print(int("10") + 5)      # 15
print(float("3.14") * 2)  # 6.28
print(str(42) + " reais") # "42 reais"
print(int(3.9))           # 3 (trunca!)
print(round(3.9))         # 4 (arredonda)
print()


# =============================================================================
# 9. EXERCÍCIOS PRÁTICOS
# =============================================================================

print("=" * 50)
print("EXERCÍCIOS")
print("=" * 50)

# --- Exercício 1: Operações matemáticas ---
print("\nEx 1 — Operações:")
print(1 + 2 + 3 + 4 + 5)        # 15
print(23 + 19 + 31 / 3)          # 52.333... (divisão tem prioridade!)
print(403 // 73)                  # 5
print(403 % 73)                   # 38
print(2 ** 10)                    # 1024
print(abs(54 - 57))              # 3
print(min(34, 29, 31))           # 29

# --- Exercício 2: Pitágoras ---
print("\nEx 2 — Pitágoras (a² + b² = c²):")
a = 3
b = 4
c_quadrado = a * a + b * b       # 9 + 16 = 25
print(f"a={a}, b={b}, c²={c_quadrado}")  # c² = 25, então c = 5

# --- Exercício 3: Manipulação de strings ---
print("\nEx 3 — Strings:")
s1 = 'ant'
s2 = 'bat'
s3 = 'cod'
print(s1 + ' ' + s2 + ' ' + s3)            # 'ant bat cod'
print(10 * (s1 + ' '))                      # 'ant ant ant ant ant ant ant ant ant ant '
print(s1 + ' ' + 2 * (s2 + ' ') + 2 * (s3 + ' '))  # 'ant bat bat cod cod '
print(7 * (' ' + s1 + ' ' + s2))           # '  ant bat ant bat...'

# --- Exercício 4: Calculadora de desconto ---
print("\nEx 4 — Desconto:")
preco = 200.0
desconto_pct = 15.0
desconto = preco * (desconto_pct / 100)
valor_total = preco - desconto
print(f"Preço: R$ {preco:.2f}")
print(f"Desconto: {desconto_pct}% = R$ {desconto:.2f}")
print(f"Valor final: R$ {valor_total:.2f}")

# --- Exercício 5: Aluguel de carro ---
print("\nEx 5 — Aluguel de carro:")
km = 350.0
dias = 5.0
preco_por_km = 0.15
preco_por_dia = 60.0
valor_total = km * preco_por_km + dias * preco_por_dia
print(f"Dias alugados: {int(dias)}")
print(f"Km percorridos: {km}")
print(f"Valor total: R$ {valor_total:.2f}")
