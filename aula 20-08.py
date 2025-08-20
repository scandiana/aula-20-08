# pessoas = {
#     'Nome' : 'Ana',
#     'idade': 18,
#     'sexo': 'feminino'
#     }

# del pessoas['sexo']
# print(pessoas.keys()) 
# # apenas o que está nas chaves
# print(pessoas.values())
# # somente os valores
# print(pessoas.items())
# # todos os itens 
# for k, v in pessoas.items():
#     print(f'A chave: {k} tem valor: {v}')

# brasil = []
# estado1 = {
#     'UF': 'Rio de Janeiro',
#     'sigla' : 'Rj'
# }

estado2 = {
    'UF': 'Sao Paulo',
    'sigla' : 'SP'
}
brasil.append(estado1)
brasil.append(estado2)
#uma lista com dicionarios dentro
print(brasil[0]['UF'])

# brasil = []
# estado = {}

# for c in range (0, 3):
#     estado['UF'] = input('Unidade Federativa:')
#     estado['sigla'] = input('Sigla do estado')
#     brasil.append(estado.copy())
# # #não vai fazer com o que foi adicionado nao sobreponha o qeue já tinha, vai fazer uma cópia mais a novo
# print(brasil)
