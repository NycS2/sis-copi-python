def escolha_servico ():

    while True:

        servico = input('>>').lower()

        if(servico =='dig'):
            preco1= 1.10
            break
        elif (servico =='ico'):
            preco1= 1.00
            break
        elif (servico =='ipb'):
            preco1= 0.40
            break
        elif (servico =='fot'):
            preco1= 0.20
            break
        else:
            print('Escolha inválida, entre com o tipo de serviço novamente.')
            print(' ')
            print('Entre com o tipo de serviço desejado')
            print('DIG - Digitalização')
            print('ICO - Impressão Colorida')
            print('IPB - Impressão Preto e Branco')
            print('FOT - Fotocópia')
            continue
    return preco1


def num_pagina(servico):
    while True:
        try:

            nupg = int(input('Entre com o número de páginas: '))
            if (nupg >= 20000):#não aceitando valores grandes

                print('Não aceitamos tantas páginas de uma vez.\nPor favor, entre com o número de páginas novamente.\n')
                continue
            break

        except ValueError:
            print('Por favor, entrar novamente com um número inteiro.')

    preco2= servico * nupg #sem desconto
    #descontos
    if (nupg < 20):
        des= 0.00
    elif (nupg >=20 and nupg < 200):
        des= 0.15 * preco2
    elif (nupg >= 200 and nupg < 2000):
        des = 0.20 * preco2
    elif (nupg >= 2000 and nupg < 20000):
        des = 0.25 * preco2

    prdes=  preco2 - des
    return prdes,nupg

def servico_extra ():
    extra=0.00

    extra=0
    while True:
        print('Deseja adicionar algum serviço?')
        print('1 - Encadernação Simples - R$ 15.00')
        print('2 - Encadernação Capa Dura - R$ 40.00')
        print('0 - Não desejo nada mais')
        x = int(input('>>'))

        if(x==1):

            extra+= 15.00
            break
        elif(x==2):
            extra+= 40.00
            break
        elif(x==0):
            extra+= 0.00
            break
        else:
            print('Escolha inválida. Tente novamente...\n')

    return extra

#Programa principal
print('Bem vindo a Copiadora da Nycole Piasson ')
print('Entre com o tipo de serviço desejado')
print('DIG - Digitalização')
print('ICO - Impressão Colorida')
print('IPB - Impressão Preto e Branco')
print('FOT - Fotocópia')
#chamando as funções
servico= escolha_servico ()
valor_final, nupg= num_pagina (servico)
extra= servico_extra ()

total = valor_final + extra  #calculo final
print(f'Total: R$ {total} (serviço: {servico} * páginas: {nupg} + extra: {extra})')

