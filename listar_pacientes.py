arquivo_pacientes = open(
    file="pacientes.csv",
    mode="r",
    encoding="utf-8"
)


registros = arquivo_pacientes.readlines()


arquivo_pacientes.close()

registro = registros[0]
valores = registro.strip().split(sep=",")

nome = valores[0]
idade = valores[1]
telefone = valores[2]

print(nome, idade, telefone, sep="\n")








