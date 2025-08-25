#Uma escola deseja fornecer a cada professor um programa que leia o nome e as notas de um aluno em determinada disciplina,
#mostre a média anual do aluno e se ele foi aprovado ou reprovado “A média da escola é 7.0” e ao final informe a média
# da turma naquela disciplina.


nome = (input("Informe seu nome "))
somanotas = 0

for i in range(4):
    nota = int(input("Informe a nota do aluno "))
    somanotas += nota

medianotas = somanotas / 4

if medianotas >= 7.00:
    situacao = "aprovado!"
else:
    situacao = "reprovado!"

print(f"Média do aluno é {medianotas}")
print(f"O aluno está {situacao}")