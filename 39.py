cadastro = dict()
cadastro['Nome'] = str(input('Nome: '))
Nascimento = int(input('Ano de nascimento: '))
cadastro['Idade'] = 2024 - Nascimento
cadastro['CLT'] = int(input('Carteira de trabalho (0 <= nao tem): '))


if cadastro['CLT'] != 0:
    cadastro['contratado'] = int(input('ano de contratacao: '))
    cadastro['salario'] = float(input('saralario: '))
    R = (cadastro['contratado'] - Nascimento) + 35
    cadastro['Aposentadoria'] = R
for k, v in cadastro.items():
    print(f' o {k} tem o valor de {v}')




