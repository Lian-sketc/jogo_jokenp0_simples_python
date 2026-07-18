from random import randint
from time import sleep

print('-=-' * 20)
print('-' * 20, 'JOGO JOKÊNPO', '-' * 20 )
print('-=-' * 20)

itens = ['PEDRA', 'PAPEL', 'TESOURA'] #Itens de chute do computador
computador = randint(0,2)

print('''SUAS OPÇÕES:
[0] PEDRA
[1] PAPEL
[2] TESOURA''')

while True: #Faz a verificação se o que foi digitado está de acordo com as opções
 jogador = int(input('Qual é a sua jogada? '))
 
 if jogador not in (0,1,2):
  print('Digite uma opção válida por favor;')
  continue
 else:
  break
  
print('-=-')  
print('JO')
print('-=-')
sleep(1)
print('-=-')
print('KEN')
print('-=-')
sleep(1)
print('-=-')
print('PO')
print('-=-')
sleep(1)

print('O computador jogou: {}'.format(itens[computador])) #Exibe o chute do computador
print('O jogador jogou: {}'.format(itens[jogador])) #Exibe o chute do jogador

if computador == 0: #Computador chutou PEDRA
   if jogador == 0:
     print('EMPATE')
   elif jogador == 1:
     print('JOGADOR VENCEU!')
   elif jogador == 2:
     print('COMPUTADOR VENCEU')
   else:
     print('jogada inválida') 
     
elif computador == 1: #Computador chutou PAPEL
  if jogador == 0:
   print('COMPUTADOR VENCEU')
  elif jogador == 1:
   print('EMPATE')
  elif jogador == 2:
    print('JOGADOR VENCEU')
  else:
     print('jogada inválida') 

elif computador == 2: #Computador escolheu tesoura
  if jogador == 0:
    print('JOGADOR VENCEU')
  elif jogador == 1:
    print('COMPUTADOR VENCEU')
  elif jogador == 2:
    print('EMPATE')
  else:
    print('Jogada inválida')

  