import os

nome:str = ''
nota1:float = 0
nota2:float = 0
nota3:float = 0
nota4:float = 0
valor_media:float = 0
dir:str = ''
arq:str = ''


def entrada():
    global nome, nota1, nota2, nota3, nota4, valor_media

    nome = input('Digite o nome do aluno: ')
    nota1 = float(input('Digite a nota 1 do aluno: '))
    nota2 = float(input('Digite a nota 2 do aluno: '))
    nota3 = float(input('Digite a nota 3 do aluno: '))
    nota4 = float(input('Digite a nota 4 do aluno: '))
    
    valor_media = med(nota1, nota2, nota3, nota4)

def med(n1, n2, n3, n4):
    media:float = 0

    media = (n1 + n2 + n3 + n4) / 4

    return media

def cadastro(nm, n1, n2, n3, n4, vlr_med):
    global dir, arq
    linha:str = ''

    dir = '/tmp/exercicios/'
    arq = 'ex21.txt'

    linha = f"{nm};{str(n1)};{str(n2)};{str(n3)};{str(n4)};{str(vlr_med)}\n"

    escreveArq(dir, arq, linha)

def escreveArq(caminho, arquivo, linha_arq):
    file_path = ''
    tipo = ''
    enc = ''

    file_path = caminho + arquivo
    
    if not os.path.exists(caminho) or not os.path.isdir(caminho):
        os.makedirs(caminho)

    os.chmod(caminho, 0o744)

    if (os.path.exists(caminho) and os.path.isdir(caminho)):
        enc = 'utf-8'

        if (os.path.exists(file_path)):
            tipo = 'a'
        else:
            tipo = 'w'
        
        with open(file_path, tipo, encoding=enc) as file:
            file.write(linha_arq)



def main():
    global valor_media
    cont = 0
    
    for cont in range(5):
        entrada()
        print(f'A média desse aluno é: {valor_media}')

        cadastro(nome, nota1, nota2, nota3, nota4, valor_media)

if __name__ == '__main__':
    main()