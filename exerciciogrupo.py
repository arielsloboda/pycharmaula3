#GRUPO: ARIEL SLOBODA, YASMIM CAMPOS, FABIANA OLIVEIRA, ERICA XIMENES

clinico = 0
pediatra = 0
qntd_pacientes = 0

resp = input("Entrar no Cadastro? Digite S para sim ou qualquer tecla para não - ").strip().upper()
while resp == "S":
    nome = input("Informe o nome do paciente ")
    idade = input("Informe a idade do paciente ")
    medico = input("Informe o nome do médico ")
    especialidade = input("Qual especialidade? Digite c para clínico médico e p para pediatria").strip().upper()
    if especialidade == "C":
        clinico += 1
        qntd_pacientes += 1
    elif especialidade == "P":
        pediatra += 1
        qntd_pacientes += 1
    else:
        print("Valor inválido! Por favor, digite C para clínico médico e P para pediatria")
        continue

    resp = input("Deseja fazer um novo cadastro? Digite S para sim ou qualquer tecla para não - ").strip().upper()

print(f"Quantidade total de pacientes do dia: {qntd_pacientes}")
print(f"Quantidade total de pediatria do dia: {pediatra}")
print(f"Quantidade total de clínica médica do dia: {clinico}")