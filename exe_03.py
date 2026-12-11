# TODO: exe_03.py
# Crie um programa para um cinema,onde o usuário informa o nome
# e a idade, e em seguida, limpa o terminal e exibe um lista de 
# 5 filmes, suas respectivas salas e a classificação indicativa.
# O usuário deverá escolher a sala do filme desejada, e o programa.
# deverá imprimir o ingresso e encerrar , caso o usuário tenha a 
#idade minima para ver o filme. Senão, o prgrama deve bloquear
# a entrada do usuário e  re-exibir o menu para que o mesmo possa
# escolher outro filme.

# Importa biblioteca
import os

os.system('cls')

nome =input("informe seu nome: ").strip().title()
idade = int(input("Informe sua idade:"))
idade_minima = 0
filme = None

os.system('cls')

while True:
    print("Sala 1 - Huck - Livre")
    print("Sala 2 - Homem de ferro - 12 anos")
    print("Sala 3 - A ferrari - 14 anos")
    print("Sala 4 - Duro de matar 4.0 - 16 anos")
    print("Sala 5 - O falcão - 18 anos")
    sala = input("Informe a sala: ").strip()
    os.system("cls")
    match sala:
        case "1":
            filme = "Huck"
            idade_minima = idade
        case "2":
            filme = "Homem de ferro"
            idade_minima = 12
        case "3":
            filme = "A ferrari"
            idade_minima = 14
        case "4":
            filme = "Duro de matar 4.0"
            Idade_minima = 16 
        case "5":
            filme = " O falcão"
            idade_minima = 18
        case _:
            print("Sala inexistente")
            continue
    if idade >= idade_minima:
        print(f"ingresso para {filme} liberado para {nome}")
        
        break
           
    else:
        print("Ingresso não pode ser impresso")
        continue
            
            



          

    
 
                  







