aluno = {} 
aluno ['nome'] = input ('nome do aluno')
#pro usuario adicionar
aluno['media'] = float(input(f'média de {aluno["nome"]}: '))

if aluno['media'] >= 7:
    aluno['situacao'] = 'Aprovado'
elif 4 <= aluno['media'] < 7:
    aluno['situacao'] = 'Recuperação'
else:
    aluno['situacao'] = 'Reprovado'
print('-='*30)

for k, v in aluno.items():
    print(f'-> {k} é igual a {v}')

print ('-='*30)
