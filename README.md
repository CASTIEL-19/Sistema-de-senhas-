# 🔐 Gerador de Senhas

## Descrição
Este programa gera senhas seguras para o usuário. Ele avalia se a senha digitada é forte ou fraca e, caso seja fraca, sugere alternativas: uma senha parecida com a original mas fortalecida, ou uma senha totalmente aleatória.

## Como usar
1. Execute o programa no terminal
2. Digite o seu nome
3. Digite uma senha de sua preferência
4. Se a senha for forte, o programa irá parabenizá-lo
5. Se a senha for fraca, escolha uma das opções:
   - `1` Tentar uma nova senha
   - `2` Gerar uma senha parecida com a sua
   - `3` Gerar uma senha aleatória

## Regras para uma senha forte
A senha deve conter:
- Uma letra maiúscula
- Uma letra minúscula
- Um número
- Um caractere especial (ex: `@`, `#`, `!`)

## Tecnologias utilizadas
- Python 3
- Biblioteca `secrets` — para geração segura de senhas
- Biblioteca `string` — para manipulação de caracteres