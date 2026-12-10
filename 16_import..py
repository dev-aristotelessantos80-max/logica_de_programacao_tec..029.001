# importra biblioteca
import os


# limpa terminal
os.system('cls')

# entrada de dados
nome = input('Informe seu nome: ').strip().title()
email =input('Informe seu e-mail: ').strip().lower()
cpf = input('Informe seu cpf: ').strip()

os.system('cls')

# saida de dados
print(f'Nome: {nome}')
print(f'E-maill: {email}')
print(f'CPF: {cpf}')