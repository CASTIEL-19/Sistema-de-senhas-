


import string
import secrets

nome= input (' Qual e seu nome?')
print (' Bem vindo ao Gerador de Senhas' , nome )
print (' Sua senha deve conter, uma letra maiuscula, um numero, e uma caracterica especial para se forte')
senha = input (' Digite sua senha ')

tem_maiuscula = False 
tem_minuscula = False
tem_numero = False
tem_especial = False

for caractere in senha: 
    if caractere.isupper():
        tem_maiuscula = True
    elif caractere.isdigit():
        tem_numero = True
    else:
        tem_especial = True

if tem_maiuscula and tem_numero and tem_especial:
    print(' sua senha e forte')
else:
    print(' sua senha e fraca')
    caracteres = string.ascii_uppercase + string.ascii_lowercase + string.digits + string.punctuation
    print(' Como sua senha e fraca, voce pode criar uma nova senha, uma senha parecida ou uma senha aleatoria ')
    print(' 1- criar nova senha ')
    print(' 2- criar senha parecida ')
    print(' 3- criar senha aleatoria ')
    escolha = input(' qual e a sua escolha?: ')
    if escolha == '1':
        nova_senha = input(' digite sua nova senha:')
        print(' Parabéns, sua senha é:', nova_senha)
    elif escolha == '2':
        senha_parecida = senha + secrets.choice(string.ascii_letters) + secrets.choice(string.digits) + secrets.choice(string.punctuation)
        print(' Parabéns, sua senha é:', senha_parecida)
    elif escolha == '3': 
        senha_aleatoria = ''
        for i in range(8):
            senha_aleatoria += secrets.choice(caracteres)
        print(' Parabéns, sua nova senha é:', senha_aleatoria)
   