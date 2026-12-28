from time import sleep
while True:

 print('==='*20)
 print('Calculadora')
 print('''
    [1] Somar
    [2] Multiplicar
    [3] Dividir
    [4] Subtrair
    [5] Maior/Menor
    [6] Raiz quadrada
    [7] porcentagem
    [8] exponenciar
    [9] Divisão inteira
    [10] Conversao de dolar / euro
    [0] Parar calculadora
    '''
)

 escolha = int(input('Qual a sua escolha: '))
 if escolha == 0:break
 conta = float(input('primeiro valor : '))
 if escolha != 6 and escolha != 10:
    conta2 = float(input('segundo valor :  '))
 if escolha == 1:
    soma = conta + conta2
    print(f'deu {soma} ')
 elif escolha == 2:
    multiplicar = conta * conta2
    print(f'deu {multiplicar}')
 elif escolha == 3:
    if conta2 == 0:
        print('nao e possivel dividir por 0')
    elif conta2 != 0:
        dividir = conta // conta2
        print(f'deu {dividir:.2f}')
    if conta2 == 0 or conta == 0:
        print('nao e possivel dividir por 0')
 elif escolha == 4:
    subtrair = conta - conta2
    print(f'deu {subtrair}')
 elif escolha == 5:
    if conta2 > conta:
     print(f' {conta2} e maior que {conta}')
    elif  conta2 < conta:
     print(f' {conta2} e menor que {conta}')
    elif conta2 == conta:
        print(f'{conta2} e igual a {conta}')
 elif escolha == 6:
     raiz = conta ** 0.5
     print(f'deu {raiz}')
 elif escolha == 7:
    porcentagem =  (conta % conta2) / 100
    print(f'{conta} de {conta2}  e igual a :{porcentagem}')
 elif escolha == 8:
    exponenciar = conta ** conta2
    print(f'deu {exponenciar}')
 elif escolha == 9:
    if conta2 == 0:
        print('nao e possivel dividir por 0')
    elif conta2 != 0:
        dividir2 = conta // conta2
        print(f'deu {dividir2:.2f}')
 elif escolha == 10:
     euro = conta / 6.8
     dolar = conta / 5.68
     print(f'com R${conta} voce pode comprar ¢{euro:.2f} euros, ou ${dolar:.2f} dolares')
 print('obrigado por testar')
 print('calculadora fechada')
 sleep(4)
