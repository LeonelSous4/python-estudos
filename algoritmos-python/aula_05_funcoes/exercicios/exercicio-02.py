



def Validar_int(pergunta, min, max):
    x = int(input(pergunta))
    while((x < min) or (x > max)):
        x = int(input(pergunta))
    return x

def existeArquivo(nomeArquivo):
    try:
        a = open(nomeArquivo, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

def criarArquivo(nomeArquivo):
    try:
        a = open(nomeArquivo, 'wt+')
        a.close()
    except:
        print('Erro ao criar o arquivo')
    else:
        print(f'Arquivo {nomeArquivo} criado com sucesso!') 









def cadastarJogo(nomeArquivo, nomeJogo, nomeConsole):
    try:
        a = open(nomeArquivo, 'at')
    except:
        print('Erro ao abrir o arquivo')
    else:
        a.write(f'{nomeJogo};{nomeConsole}\n')
        print(f'Jogo {nomeJogo} cadastrado com sucesso!')
    finally:
        a.close()
        print('Operação de cadastro finalizada.')



def listarArquivo(nomeArquivo):
    try: 
        a = open(nomeArquivo, 'rt')
    except:
        print('Erro ao ler o arquivo')
    else:
        print(a.read())
    finally:   
        a.close()
        print('Operação de leitura finalizada.')




arquivo = 'games.txt'
if existeArquivo(arquivo):
    print('arquivo localizado no computador')
else:
    print('arquivo inexistente')
    criarArquivo(arquivo)











# progama principal

while True:
    print('\n--- MENU ---')
    print('1 - Cadastrar novo item')
    print('2 - Listar cadastrados')
    print('3 - SAIR')





    # Ajustado o limite para 3, para que o usuário consiga sair!
    op = Validar_int('Escolha a opção desejada: ', 1, 3)

    if op == 1:
        print('Iniciando cadastro...') 
        nomeJogo = input('Nome do jogo: ')
        nomeConsole = input('Nome Do Console: ')
        cadastarJogo(arquivo, nomeJogo, nomeConsole)
        # cadastrar_item() 
        
    
    elif op == 2:
        print('Listando itens...') 
        # listar_itens()
        listarArquivo(arquivo)
        
    
    elif op == 3:
        print('Encerrando programa...')
        break