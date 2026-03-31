import os

valor:int = 0
dir:str = ''
arq = ''

def mult(vlr, tab):
    res:int = 0

    res = (vlr * tab)

    return res

def grava(c, rslt):
    global dir, arq, valor
    file_path = '' 
    tipo = ''
    enc = '' 
    linha = ''

    linha = str(valor) + ' * ' + str(c) + ' = ' + str(rslt) + '\n'

    arq = 'ex34.txt'
    dir = '/tmp/exercicios/'
    file_path = dir + arq

    if not (os.path.exists(dir) or not os.path.isdir(dir)):
        os.makedirs(dir)
        
    os.chmod(dir, 0o744)


    if (os.path.exists(dir) and os.path.isdir(dir)):
        tipo = 'w'
        enc = 'utf-8'

        if os.path.exists(file_path) and c > 1:
            tipo = 'a'

        with open(file_path, tipo, encoding=enc) as file:
            file.write(linha)

def main():
    global valor

    cont:int = 0
    result:int = 0

    while valor < 1 or valor > 10:
        valor = int(input("Digite um valor entre 1 e 10: "))

    for cont in range(1, 11):
        result = mult(valor, cont)
        grava(cont, result)

if __name__ == "__main__":
    main()