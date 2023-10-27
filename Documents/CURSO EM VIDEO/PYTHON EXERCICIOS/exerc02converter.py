# num_decimal = 10
# num_octal = oct(num_decimal)
# print(num_octal)

num = int(input('Digite um numero: '))
print(''' Escolha umas das bases numêricas
      [1] converter para binario
      [2] converter para octal
      [3] converter para hexadecimal''') 
opcao = int(input('Digite sua opção: '))

if opcao == 1:
    print(f'O {num} converte em binario é {bin(num)[2:]}')
elif opcao == 2:
    print(f' O número {num} convertido para Octal é {oct(num)} ') 
elif opcao == 3:
    print(f'O número {num} convertido para Hexadecimal é {hex(num)}')
else:
    print('Você não digitou um numero')