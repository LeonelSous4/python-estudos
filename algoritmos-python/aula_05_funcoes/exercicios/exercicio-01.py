
def valida_numero(pergunta, min, max):
    x = int(input(pergunta))
    while x < min or x > max:
        x = int(input(pergunta))
    return x   

def fatorial(n):
        
  

        resultado = 1
        while n > 1:
            resultado *= n  # Acumula o valor (mesmo que resultado = resultado * n)
            n -= 1          # Decrementa o n (mesmo que n = n - 1)
        print(resultado)

x = valida_numero('Digite um número para calcular o fatorial: ', 0, 999999)
fatorial(x)       
    
